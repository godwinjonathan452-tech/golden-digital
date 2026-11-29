#!/usr/bin/env python3
"""GOLDEN DIGITAL — static verification suite.

Read-only checks against the published site (site/) and the deployment
workflow. Run with:  python3 tests/check_site.py
Exit code 0 = all checks passed; 1 = at least one failure.

Dependencies: python3 stdlib + pyyaml; node is used for JS syntax
checking when available (the check is skipped, with a visible note, if not).
"""

from __future__ import annotations

import html.parser
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
INDEX = SITE / "index.html"
WORKFLOW = ROOT / ".github" / "workflows" / "static.yml"

results: list[tuple[str, bool, str]] = []


def check(name: str, fn) -> None:
    try:
        ok, detail = fn()
    except Exception as exc:  # a crashing check is a failing check
        ok, detail = False, f"raised {type(exc).__name__}: {exc}"
    results.append((name, ok, detail))


class Collector(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.refs: list[tuple[str, str]] = []
        self.tags: list[str] = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        d = dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])
        for attr in ("src", "href"):
            if attr in d and d[attr]:
                self.refs.append((attr, d[attr]))


def parse():
    c = Collector()
    c.feed(INDEX.read_text(encoding="utf-8"))
    return c


FAVICON_RE = re.compile(r'<link[^>]+rel=["\']icon["\'][^>]*>', re.IGNORECASE)


def favicon_declared():
    """A missing icon makes every browser ask for /favicon.ico and log a 404."""
    match = FAVICON_RE.search(INDEX.read_text(encoding="utf-8"))
    if not match:
        return False, "no <link rel=\"icon\"> — browsers fall back to /favicon.ico"
    tag = match.group(0)
    href = re.search(r'href=["\']([^"\']+)["\']', tag)
    if not href:
        return False, f"icon link without href: {tag}"
    value = href.group(1)
    if value.startswith("data:image/svg+xml"):
        return ("%3Csvg" in value or "<svg" in value), (
            "inline SVG icon declared" if ("%3Csvg" in value or "<svg" in value)
            else "data URI is not an SVG"
        )
    path = SITE / value.lstrip("./")
    return path.is_file(), f"icon file {value}: {'present' if path.is_file() else 'MISSING'}"


def site_scripts_all_referenced():
    """Every published .js must be loaded by the page; dead files confuse review."""
    index = INDEX.read_text(encoding="utf-8")
    orphans = [
        js.name for js in sorted(SITE.glob("*.js"))
        if f'"{js.name}"' not in index and f"'{js.name}'" not in index
    ]
    return not orphans, "every published script is referenced" if not orphans else f"unreferenced: {orphans}"


def html_parses():
    c = parse()
    return len(c.tags) > 50, f"{len(c.tags)} tags parsed"


def no_duplicate_ids():
    c = parse()
    seen, dupes = set(), set()
    for i in c.ids:
        (dupes if i in seen else seen).add(i)
    return not dupes, "no duplicate ids" if not dupes else f"duplicates: {sorted(dupes)}"


def local_assets_exist():
    c = parse()
    missing = []
    for attr, val in c.refs:
        if val.startswith(("http://", "https://", "//", "#", "mailto:", "data:")):
            continue
        if not (SITE / val.split("?")[0]).resolve().exists():
            missing.append(f"{attr}={val}")
    return not missing, "all local assets present" if not missing else f"missing: {missing}"


def no_root_absolute_assets():
    c = parse()
    bad = [v for _, v in c.refs if v.startswith("/") and not v.startswith("//")]
    return not bad, "no root-absolute paths" if not bad else f"root-absolute: {bad}"


def anchors_resolve():
    c = parse()
    ids = set(c.ids)
    missing = sorted({v[1:] for _, v in c.refs if v.startswith("#") and len(v) > 1} - ids)
    return not missing, "all in-page anchors resolve" if not missing else f"dangling: {missing}"


def js_syntax_ok():
    if not subprocess.run(["which", "node"], capture_output=True).stdout.strip():
        return True, "SKIPPED — node not installed"
    bad = []
    for js in sorted(list(SITE.glob("*.js")) + list((ROOT / "src").glob("*.js"))):
        r = subprocess.run(["node", "--check", str(js)], capture_output=True, text=True)
        if r.returncode != 0:
            bad.append(f"{js.name}: {r.stderr.strip().splitlines()[:1]}")
    return not bad, "all JS files parse" if not bad else f"syntax errors: {bad}"


def inline_js_parses():
    if not subprocess.run(["which", "node"], capture_output=True).stdout.strip():
        return True, "SKIPPED — node not installed"
    source = INDEX.read_text(encoding="utf-8")
    blocks = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", source, re.S)
    blocks = [b for b in blocks if b.strip()]
    if not blocks:
        return True, "no inline scripts"
    import tempfile

    bad = []
    for i, block in enumerate(blocks):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
            fh.write(block)
            path = fh.name
        try:
            r = subprocess.run(["node", "--check", path], capture_output=True, text=True)
            if r.returncode != 0:
                bad.append(f"block {i + 1}: {r.stderr.strip().splitlines()[:1]}")
        finally:
            Path(path).unlink(missing_ok=True)
    return not bad, (
        f"{len(blocks)} inline script(s) parse" if not bad else f"syntax errors: {bad}"
    )


INTERNAL_SUFFIXES = {".md", ".pdf", ".docx", ".doc", ".py", ".yml", ".yaml", ".sh", ".toml", ".env"}


def site_publishes_no_internal_files():
    leaked = []
    for path in sorted(SITE.rglob("*")):
        if not path.is_file():
            continue
        if path.name.startswith(".") or path.suffix.lower() in INTERNAL_SUFFIXES:
            leaked.append(str(path.relative_to(SITE)))
    return not leaked, (
        f"{len(list(SITE.rglob('*')))} entries, all public assets"
        if not leaked
        else f"internal files would be published: {leaked}"
    )


def noscript_fallback_present():
    source = INDEX.read_text(encoding="utf-8")
    match = re.search(r"<noscript>(.*?)</noscript>", source, re.S)
    if not match:
        return False, "no noscript message"
    text = re.sub(r"<[^>]+>", " ", match.group(1)).strip()
    mentions_studios = "Studio" in text
    return bool(text) and mentions_studios, (
        f"{len(text)} chars of fallback text" if mentions_studios else "fallback does not name the affected tools"
    )


def workflow_publishes_site_only():
    if not have_yaml():
        return True, "SKIPPED — pyyaml not installed (CI installs it)"

    import yaml

    doc = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    steps = doc["jobs"]["deploy"]["steps"]
    uploads = [s for s in steps if str(s.get("uses", "")).startswith("actions/upload-pages-artifact")]
    if len(uploads) != 1:
        return False, f"expected exactly 1 upload step, found {len(uploads)}"
    with_block = uploads[0]["with"]
    if list(with_block.keys()) != ["path"]:
        return False, f"expected only 'path', got {list(with_block.keys())}"
    if with_block["path"] != "./site":
        return False, f"upload path is {with_block['path']!r}, expected './site'"
    return True, "single upload path = ./site"


def deploy_triggers_manual_only():
    """Merging to main must publish nothing; only a human starts a deploy."""
    if not have_yaml():
        return True, "SKIPPED — pyyaml not installed (CI installs it)"

    import yaml

    doc = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    # PyYAML reads the bare key `on` as the boolean True.
    triggers = doc.get(True, doc.get("on"))
    if not isinstance(triggers, dict):
        return False, f"unreadable trigger block: {triggers!r}"
    names = set(triggers)
    if "push" in names:
        return False, "push trigger present: merging to main would publish automatically"
    if names != {"workflow_dispatch"}:
        return False, f"expected only workflow_dispatch, found {sorted(names)}"
    return True, "workflow_dispatch only — merging publishes nothing"


def deploy_requires_main_ref():
    """A manual run from a feature branch must not reach the live site."""
    if not have_yaml():
        return True, "SKIPPED — pyyaml not installed (CI installs it)"

    import yaml

    doc = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    jobs = doc.get("jobs") or {}
    if set(jobs) != {"deploy"}:
        return False, f"unexpected jobs: {sorted(jobs)}"
    guard = str(jobs["deploy"].get("if") or "")
    normalised = guard.replace("refs/heads/main'", "refs/heads/main")
    if "refs/heads/main" not in normalised:
        return False, f"deploy job has no main-only ref guard (if: {guard!r})"
    return True, f"deploy job guarded: {guard.strip()}"


SECRET_PATTERNS = [
    (r"service_role", "Supabase service_role"),
    (r"sb_secret", "Supabase secret key"),
    (r"sk-[A-Za-z0-9]{20,}", "OpenAI-style secret key"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key block"),
    (r"(?i)\bapi[_-]?key\b\s*[:=]\s*['\"][A-Za-z0-9_\-]{20,}", "hardcoded api key"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key"),
]


def no_secrets_in_site():
    hits = []
    for f in SITE.rglob("*"):
        if not f.is_file():
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        for pattern, label in SECRET_PATTERNS:
            if re.search(pattern, text):
                hits.append(f"{f.relative_to(ROOT)}: {label}")
    return not hits, "no secret patterns found" if not hits else f"found: {hits}"


def no_source_maps_or_env_in_site():
    bad = [str(p.relative_to(ROOT)) for p in SITE.rglob("*") if p.suffix == ".map" or p.name.startswith(".env")]
    return not bad, "none published" if not bad else f"found: {bad}"


def internal_docs_not_published():
    offenders = [n for n in ("AGENTS.md", "GOLDEN_MASTER_BLUEPRINT.md", "README.txt") if (SITE / n).exists()]
    offenders += [d + "/" for d in ("agents", "docs", "tests") if (SITE / d).exists()]
    return not offenders, "internal material stays outside site/" if not offenders else f"published: {offenders}"


def menu_toggle_class_correct():
    """Regression test for the header button class typo."""
    text = INDEX.read_text(encoding="utf-8")
    m = re.search(r'<button[^>]*id="menuToggle"[^>]*>', text)
    if not m:
        return False, "menuToggle button not found"
    class_match = re.search(r'class="([^"]*)"', m.group(0))
    if not class_match:
        return False, "menuToggle button has no class attribute"
    classes = class_match.group(1).split()
    if "menu-toggle" not in classes:
        return False, f"class={classes!r} lacks 'menu-toggle' (hamburger visible on desktop)"
    return True, f"class={classes!r}"


def canvas_text_fitting_present():
    """Regression test for canvas text overflow in the video studio."""
    if "measureText" not in INDEX.read_text(encoding="utf-8"):
        return False, "no measureText usage — long text overflows the 720px frame"
    return True, "measureText-based fitting present"


def stylesheet_reachable():
    css = (SITE / "styles.css").read_text(encoding="utf-8")
    return css.count("@media") >= 2, f"{css.count('@media')} media queries"


def skip_link_present():
    source = INDEX.read_text(encoding="utf-8")
    match = re.search(r'<a[^>]*class="skip-link"[^>]*href="#([\w-]+)"', source)
    if not match:
        return False, "no skip link"
    target = match.group(1)
    exists = re.search(r'id="%s"' % re.escape(target), source) is not None
    return exists, f"targets #{target}" if exists else f"target #{target} missing"


def labels_associated():
    source = INDEX.read_text(encoding="utf-8")
    ids = set(re.findall(r'id="([^"]+)"', source))
    labels = re.findall(r"<label([^>]*)>", source)
    unassociated = []
    for attrs in labels:
        match = re.search(r'for="([^"]+)"', attrs)
        target = match.group(1) if match else None
        if target not in ids:
            unassociated.append(target or "(no for attribute)")
    return not unassociated, (
        f"{len(labels)} label(s) associated" if not unassociated else f"unassociated: {unassociated}"
    )


def cdn_scripts_pinned():
    source = INDEX.read_text(encoding="utf-8")
    external = re.findall(r"<script[^>]*src=\"(https?://[^\"]+)\"[^>]*>", source)
    if not external:
        return True, "no external scripts"
    unpinned = []
    for url in external:
        tag = re.search(r"<script[^>]*src=\"" + re.escape(url) + r"\"[^>]*>", source).group(0)
        versioned = re.search(r"@\d+\.\d+\.\d+", url) is not None
        if not versioned or "integrity=" not in tag:
            unpinned.append(url)
    return not unpinned, (
        f"{len(external)} external script(s) pinned with SRI"
        if not unpinned
        else f"unpinned or missing SRI: {unpinned}"
    )


def have_yaml():
    try:
        import yaml  # noqa: F401
        return True
    except ImportError:
        return False


def all_yaml_parses():
    if not have_yaml():
        return True, "SKIPPED — pyyaml not installed (CI installs it)"

    import yaml

    files = sorted(
        p for p in ROOT.rglob("*.yml") if ".git/" not in str(p) and "node_modules" not in str(p)
    ) + sorted(p for p in ROOT.rglob("*.yaml") if ".git/" not in str(p))
    if not files:
        return True, "no YAML files"
    bad = []
    for f in files:
        try:
            yaml.safe_load(f.read_text(encoding="utf-8"))
        except Exception as exc:
            bad.append(f"{f.relative_to(ROOT)}: {exc}")
    return not bad, f"{len(files)} file(s) parse" if not bad else f"invalid: {bad}"


def docs_registers_exist():
    required = [
        "AGENTS.md",
        "docs/PROJECT_MASTER_REGISTER.md",
        "docs/ROADMAP.md",
        "docs/SECURITY_REGISTER.md",
        "docs/TEST_REGISTER.md",
        "docs/DECISIONS.md",
        "docs/HISTORICAL_RECOVERY_REGISTER.md",
        "agents/GACOS.md",
        "agents/roster.md",
    ]
    missing = [f for f in required if not (ROOT / f).exists()]
    return not missing, f"all {len(required)} present" if not missing else f"missing: {missing}"


def main() -> int:
    for name, fn in [
        ("html_parses", html_parses),
        ("favicon_declared", favicon_declared),
        ("site_scripts_all_referenced", site_scripts_all_referenced),
        ("no_duplicate_ids", no_duplicate_ids),
        ("local_assets_exist", local_assets_exist),
        ("no_root_absolute_assets", no_root_absolute_assets),
        ("anchors_resolve", anchors_resolve),
        ("js_syntax_ok", js_syntax_ok),
        ("inline_js_parses", inline_js_parses),
        ("stylesheet_reachable", stylesheet_reachable),
        ("skip_link_present", skip_link_present),
        ("labels_associated", labels_associated),
        ("noscript_fallback_present", noscript_fallback_present),
        ("site_publishes_no_internal_files", site_publishes_no_internal_files),
        ("all_yaml_parses", all_yaml_parses),
        ("cdn_scripts_pinned", cdn_scripts_pinned),
        ("docs_registers_exist", docs_registers_exist),
        ("workflow_publishes_site_only", workflow_publishes_site_only),
        ("deploy_triggers_manual_only", deploy_triggers_manual_only),
        ("deploy_requires_main_ref", deploy_requires_main_ref),
        ("no_secrets_in_site", no_secrets_in_site),
        ("no_source_maps_or_env_in_site", no_source_maps_or_env_in_site),
        ("internal_docs_not_published", internal_docs_not_published),
        ("menu_toggle_class_correct", menu_toggle_class_correct),
        ("canvas_text_fitting_present", canvas_text_fitting_present),
    ]:
        check(name, fn)

    width = max(len(n) for n, _, _ in results) + 2
    failures = sum(1 for _, ok, _ in results if not ok)
    print("\nGOLDEN DIGITAL — static verification\n" + "=" * (width + 42))
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL':4}  {name:<{width}}  {detail}")
    print("=" * (width + 42))
    print(f"{len(results) - failures}/{len(results)} checks passed")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
