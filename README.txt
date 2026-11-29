GOLDEN DIGITAL — Starter Website v0.1

WHAT THIS IS
A responsive first website for GOLDEN DIGITAL. It includes:
- A professional landing page
- Feature overview
- A template-based Marketing Studio preview
- Marketplace preview section
- Founder attribution

IMPORTANT
The Marketing Studio in this first version uses simple templates in the browser.
It is NOT connected to a real AI model, user accounts, a database, payments,
product listings, or live advertising. Those features must be developed and
tested in later stages. Do not advertise these planned features as operational.

CURRENT REPOSITORY STRUCTURE
The website that is published lives in the site/ folder:
- site/index.html
- site/styles.css
- site/app.js
- site/auth.js        (Supabase handlers - not yet connected to any form)
- site/favicon        (inline SVG icon in index.html - no separate file)

Everything outside site/ is internal and must never be published:
documentation, agent configurations, registers, tests and the blueprint.

Unfinished code that is not part of the published site lives in src/:
- src/golden-core.js  (GOLDEN CORE classifier, v0.1 - no page loads it yet; keep it
                       out of site/ until something actually uses it)

HOW TO USE ON ANDROID
1. Open github.com in Chrome and sign in.
2. Open the golden-digital repository.
3. To change a page, edit the file inside site/ (choose the file, then the
   pencil icon). To add a file, use Add file > Upload files and place it in site/.
4. Commit the change to a branch, not directly to main.
5. In the repository, open Settings > Pages.
6. Under Build and deployment, set Source to "GitHub Actions". The workflow in
   .github/workflows/static.yml publishes only the site/ folder.
7. Wait for the workflow to finish. The website address appears in Settings > Pages.

If the phone interface hides a button, use Chrome's menu and select
"Desktop site".

IMPORTANT DEPLOYMENT NOTE
GitHub Pages was originally set to "Deploy from a branch - main - / (root)".
That configuration publishes the whole repository, including internal documents,
and it conflicts with the site/ structure. It must be changed to "GitHub Actions"
before the site/ structure is merged, otherwise the home page will be missing.

HOW TO RUN THE TESTS
python3 tests/check_site.py
node tests/check_canvas_text.js

FREE-TIER NOTE
GitHub Pages can host a static public website for free within its published
limits. This starter does not require paid AI credits or an API key.
A custom domain, real AI API usage, payment processing, database scale,
and Google Play publishing may involve costs later.

FOUNDER
Founded by Godwin Jonathan.
