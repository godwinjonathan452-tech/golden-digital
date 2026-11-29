GOLDEN DIGITAL — DEVELOPMENT CHANGELOG

Founder: Godwin Jonathan

This document records the development history of GOLDEN DIGITAL.

Project History

November 8, 2026

- Initial GOLDEN DIGITAL website development.
- GitHub repository established.
- Starter website published through GitHub Pages.

November 9, 2026

- Creative Director development update.
- Advertising concepts, presenter selection, music, narration and storyboards.

November 11, 2026

- GOLDEN CORE development.
- Unified platform architecture discussed.
- GOLDEN SHIELD security requirements established.
- Commit recorded: b691a09.

Documentation Update

November 11, 2026

- GOLDEN_MASTER_BLUEPRINT.md created and saved, as confirmed by the founder.
- Project vision, modules, account requirements, AI credits, security and roadmap documented.

Publishing Safety and Audit Session

November 27, 2026

- Stage: repository hardening / audit.
- Files affected: app.js, auth.js, golden-core.js, index.html, styles.css moved into site/; .github/workflows/static.yml; .gitignore.
- Changes made: public assets relocated to site/; Pages artifact path changed to ./site; .gitignore added.
- Reason: the workflow previously uploaded the repository root, so internal documentation and any future .env or key file would have been published publicly.
- Tests performed: local server rooted at site/ - all 5 assets 200; internal documents 404.
- Bugs discovered: none in the site itself.
- Bugs fixed: publishing scope.
- Remaining work: GitHub Pages must be switched to the GitHub Actions source before this can be merged (it is currently set to legacy branch deploy from the repository root, and merging would remove the root index.html).
- Next development step: full repository audit against Master Blueprint v5.0.

Overnight Hardening Session

November 28, 2026 · 22:23 · branch agent/overnight-hardening · commit a2b5f66

- Stage: test infrastructure.
- Files affected: tests/check_site.py (new).
- Changes made: 14 static checks - HTML structure, duplicate ids, asset resolution, in-page anchors, JS syntax, YAML validity, publish scope, secret patterns, plus two regression tests.
- Reason: the project had no tests at all, so no feature could be honestly marked TESTED.
- Tests performed: python3 tests/check_site.py - 12/14 passed, exit 1.
- Bugs discovered: two confirmed - header button class "men u-toggle", canvas description overflow.
- Bugs fixed: none in this commit (tests written first).
- Remaining work: fix the two bugs; extend the suite.
- Next development step: fix the header class typo.

November 28, 2026 · 22:24 · commit 3f6070a

- Stage: bug fix.
- Files affected: site/index.html.
- Changes made: class "men u-toggle" corrected to "menu-toggle"; aria-controls="mainNav" added.
- Reason: the split class meant the responsive CSS never applied, so the hamburger button appeared on desktop next to the nav links.
- Tests performed: check_site.py - 13/14; desktop browser screenshot confirms the button is gone from the nav.
- Bugs fixed: stray desktop hamburger button.
- Remaining work: canvas overflow.
- Next development step: canvas text layout.

November 28, 2026 · 22:25 · commit b456261

- Stage: bug fix.
- Files affected: site/index.html; tests/check_canvas_text.js (new).
- Changes made: added wrapLines, fitLines and drawFittedText; product name, description, price and contact now wrap, shrink and ellipsize instead of overflowing the 720px canvas.
- Reason: the description was truncated at 65 characters and drawn at a fixed 25px, running off the frame; name, price and contact had the same weakness.
- Tests performed: node tests/check_canvas_text.js - 7/7 (executes the real functions from index.html against a stub context); check_site.py - 14/14; browser render confirmed.
- Bugs fixed: canvas text overflow.
- Remaining work: real narration, music, captions and video generation remain unimplemented.
- Next development step: governance documentation.

November 28, 2026 · 22:28 · commit 67c8e68

- Stage: governance foundation (GACOS stage G0).
- Files affected: AGENTS.md, agents/GACOS.md, agents/roster.md, docs/PROJECT_MASTER_REGISTER.md, docs/ROADMAP.md, docs/SECURITY_REGISTER.md, docs/TEST_REGISTER.md, docs/DECISIONS.md, docs/HISTORICAL_RECOVERY_REGISTER.md, .github/ISSUE_TEMPLATE/task.yml, tests/check_site.py.
- Changes made: created the project registers the blueprint requires, the 50-seat roster, the GACOS architecture and the task template; added YAML and register-presence checks.
- Reason: v5.0 §11 and §14 require a task registry, shared memory and registers before workforce work can begin; the project had none.
- Tests performed: check_site.py - 16/16.
- Bugs discovered: GitHub Pages is configured for legacy branch deployment from the repository root; the custom workflow fails at its deploy step, and the entire repository (including internal documents) is publicly downloadable.
- Bugs fixed: none - requires a founder settings change.
- Remaining work: 50 seats defined but none active; deployment blocker outstanding.
- Next development step: founder switches Pages source to GitHub Actions, then the site/ restructure can merge.

November 28, 2026 · 22:31 · commit pending

- Stage: bug fix (found during end-to-end Creative Director test).
- Files affected: site/app.js; tests/check_narration.js (new); .github/workflows/ci.yml (new, earlier this session); docs/TEST_REGISTER.md; docs/PROJECT_MASTER_REGISTER.md.
- Changes made: added asSentence() so generated narration separates sentences when the user's description has no closing punctuation; added a narration test; added a verification CI workflow that runs all three test files on pull requests and development branches (it never deploys and uses no secrets).
- Reason: the Creative Director narration read "...for every customer Discover the difference today" - two sentences ran together, which would sound wrong once real text-to-speech is added.
- Tests performed: node tests/check_narration.js - 7/7; check_site.py - 16/16; check_canvas_text.js - 7/7; browser re-test of the Creative Director now reads "...for every customer. Discover the difference today."
- Bugs discovered: the narration sentence-join defect above; also confirmed the browser can serve a cached app.js after an edit (cache-busting needed when verifying changes locally).
- Bugs fixed: narration sentence join.
- Remaining work: no narration audio yet; the copy button's clipboard write could not be verified in this environment (the fallback label was verified instead).
- Next development step: real text-to-speech for the narration, then MP4 export.

November 28, 2026 · 22:40 · commit pending

- Stage: accessibility improvement.
- Files affected: site/index.html, site/styles.css, tests/check_site.py, docs/PROJECT_MASTER_REGISTER.md, docs/TEST_REGISTER.md.
- Changes made: added a "Skip to content" link targeting <main id="main">; added :focus-visible outlines for links, buttons and form fields; associated the five Video Studio labels with their inputs; gave the decorative hero graphic role="img" so its label is announced; added two automated checks (skip_link_present, labels_associated).
- Reason: keyboard and screen-reader users could not jump past the navigation, could not see focus, and the Video Studio inputs were announced without names.
- Tests performed: check_site.py - 18/18; browser load on a clean origin confirms the skip link is hidden until focused and the layout is unchanged.
- Bugs discovered: browser caching can silently hide CSS changes during local verification (found when the skip link first appeared unstyled).
- Bugs fixed: unlabelled form controls; missing focus indication; no bypass mechanism.
- Remaining work: contrast audit, captions, screen-reader and keyboard-only walkthroughs.
- Next development step: real text-to-speech narration for the Video Studio.

November 28, 2026 · 22:45 · commit pending

- Stage: security hardening.
- Files affected: site/index.html, tests/check_site.py, docs/SECURITY_REGISTER.md, docs/DECISIONS.md, docs/TEST_REGISTER.md.
- Changes made: the Supabase library loaded from jsDelivr is now pinned to version 2.119.2 with a sha384 integrity hash and crossorigin anonymous, instead of the floating @2 tag; added an automated check that fails if any external script is unpinned or unsigned.
- Reason: with @2 the CDN decided which code ran in every visitor's browser. A modified or broken release would have executed on the live site.
- Tests performed: hash computed from the real CDN file; a scratch page loading the pinned URL with the integrity attribute ran in the browser and confirmed window.supabase.createClient exists; the full site still renders with the pinned script; check_site.py - 19/19.
- Bugs discovered: none new.
- Bugs fixed: unpinned third-party dependency (security register SEC-14).
- Remaining work: version bumps are now a deliberate 5-step manual process, documented in docs/DECISIONS.md E-05.
- Next development step: real text-to-speech narration for the Video Studio.
- Also confirmed: the verification workflow now passes on GitHub Actions (run 46197451956), so tests run on every branch push and pull request.

November 28, 2026 · 22:52 · commit pending

- Stage: mobile robustness and test coverage.
- Files affected: site/index.html, tests/check_canvas_text.js, tests/check_site.py, docs/TEST_REGISTER.md.
- Changes made: product photos are downscaled so their long edge is at most 1600 pixels before they are drawn, and the temporary blob URL is released once the smaller copy exists; choosing a non-image file now states clearly whether the previous photo is still in use; added a check that syntax-checks the inline Video Studio script, which the previous JS check did not cover.
- Reason: a modern phone photo decodes to roughly 50 MB of bitmap memory and can kill a low-end Android tab while the video is generated; the inline script had no syntax coverage at all.
- Tests performed: check_canvas_text.js - 12/12 including five new downscale cases against the real function; check_site.py - 20/20 including the new inline script check; browser smoke test confirms the Create button still validates and reports missing photo.
- Bugs discovered: the previous photo stayed in use after a failed upload with no indication that this happened.
- Bugs fixed: unbounded photo memory use; misleading upload error text; untested inline script.
- Remaining work: the downscale path itself still needs one manual test with a real phone photo on a real device.
- Next development step: real text-to-speech narration for the Video Studio.

November 28, 2026 · 22:57 · commit pending

- Stage: robustness for visitors without JavaScript.
- Files affected: site/index.html, site/styles.css, tests/check_site.py.
- Changes made: added a short message shown only when JavaScript is disabled, explaining that the rest of the page still works but the Marketing Studio and Video Studio need it; added a check that the message exists and names the affected tools.
- Reason: with JavaScript off, the studio panels simply did nothing, with no explanation.
- Tests performed: check_site.py - 21/21 including noscript_fallback_present; browser load on a clean origin confirms the normal page is unchanged.
- Bugs discovered: none new.
- Bugs fixed: silent failure for no-JavaScript visitors.
- Remaining work: a screen-reader and keyboard-only pass is still outstanding.
- Next development step: real text-to-speech narration for the Video Studio.

November 29, 2026 · 09:20 · commit pending

- Stage: deployment platform verification.
- Files affected: docs/DECISIONS.md, docs/SECURITY_REGISTER.md, docs/ROADMAP.md, docs/TEST_REGISTER.md, docs/PROJECT_MASTER_REGISTER.md, AGENTS.md, tests/check_site.py.
- Changes made: recorded that the founder switched GitHub Pages to the GitHub Actions source and that P-4, SEC-02 and decision D-004 are therefore resolved; added a check that refuses to publish internal files if they are ever placed in site/; made the three YAML checks skip clearly instead of failing red when pyyaml is absent locally; hardened the suite to 22 checks.
- Reason: the deployment platform changed, so the records that described the old platform were wrong and would mislead the next session.
- Tests performed: check_site.py - 22/22 with pyyaml, and 22/22 with pyyaml hidden (three checks report SKIPPED); the new publishing guard was proved by dropping a NOTES.md into site/ (FAIL) and removing it (PASS); canvas 12/12; narration 7/7; Pages API and live URL probed directly.
- Bugs discovered: main's static.yml still publishes the repository root, so a push to main today would publish docs/ and agents/, which already answer HTTP 200; none of tonight's fixes are live because the deployed commit predates them.
- Bugs fixed: a local environment without pyyaml reported three false failures; nothing now stops an internal document being placed in site/.
- Remaining work: the branch is not merged and not deployed. Waiting for founder approval.
- Next development step: after approval, merge and watch the first workflow-based deployment; before that, nothing should be pushed to main.

November 29, 2026 · 09:45 · commit pending

- Stage: deployment control.
- Files affected: .github/workflows/static.yml, tests/check_site.py, docs/DECISIONS.md, docs/SECURITY_REGISTER.md, docs/ROADMAP.md, docs/TEST_REGISTER.md, AGENTS.md.
- Changes made: the Pages workflow no longer runs on push, so merging to main publishes nothing; it runs only when a person starts it manually, and the deploy job is skipped unless the run is on main; replaced the old push-trigger check with two checks that fail if either guard is removed; recorded the decision as D-006 and the control as SEC-15.
- Reason: after the Pages source moved to GitHub Actions, merging and publishing had become the same action with no review step.
- Tests performed: check_site.py - 23/23; mutation tests prove both new checks fail when the push trigger is re-added or the main-only guard is deleted; canvas 12/12; narration 7/7.
- Bugs discovered: none new.
- Bugs fixed: merge-triggered publishing without review.
- Remaining work: the gate protects main only after this branch merges; the first manual deployment is still to be done by the founder.
- Next development step: merge after review, then the founder triggers the first manual deployment.

November 29, 2026 · 02:10 · commit pending

- Stage: pre-deployment cleanup.
- Files affected: site/index.html, site/golden-core.js -> src/golden-core.js, tests/check_site.py, README.txt, AGENTS.md, docs/DECISIONS.md, docs/HISTORICAL_RECOVERY_REGISTER.md, docs/TEST_REGISTER.md.
- Changes made: declared an inline SVG favicon so browsers stop requesting /favicon.ico; moved the unreferenced golden-core.js out of the published site into src/ without changing a byte of it; added two checks that guard both fixes and extended the JS syntax check to src/.
- Reason: the pre-deployment audit found a favicon 404 in every visitor's console and a published file the page never loads.
- Tests performed: check_site.py - 25/25; both new checks mutation-tested and failing when the fix is undone; browser run shows the icon rendering 150x150 with gold and dark pixels, zero requests for favicon.ico, zero 4xx, zero console errors; canvas 12/12; narration 7/7.
- Bugs discovered: golden-core.js is approved content recorded in the blueprint (commit b691a09), GD-029 and README, so deleting it would have destroyed project history.
- Bugs fixed: favicon 404; dead file shipped in the public bundle.
- Remaining work: nothing merged or deployed. The core stays unwired until something uses it.
- Next development step: first manual deployment after founder approval.

Permanent Update Format

Every future development update must contain:

1. Date and time.
2. Development stage.
3. Files affected.
4. Changes made.
5. Reason for the changes.
6. Tests performed and their results.
7. Bugs discovered.
8. Bugs fixed.
9. Remaining work.
10. Next development step.

Development Status Rules

- PLANNED: Not yet implemented.
- IN PROGRESS: Currently being developed.
- IMPLEMENTED: Code or functionality has been added.
- TESTED: Functionality has been tested successfully.
- VERIFIED: Implementation and test results have been independently checked.

Never mark a feature as completed without evidence.

Permanent Principle

Every important GOLDEN DIGITAL update must be recorded here.

No important decision, change, correction or development milestone should be silently forgotten.
