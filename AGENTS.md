# Agent Instructions

Guidelines for AI coding agents contributing to **Awesome Notification Services** (a curated
list built with Zensical). Follow `CONTRIBUTING.md` for full contributor rules.

## Repository layout

- `docs/<category>/<slug>.md` - one Markdown file per service (lowercase hyphenated slug).
- Valid categories (do not invent new ones or use old names like `email-sms` / `mobile-push`):
  - `self-hosted-push` - Self-Hosted Push & Alerting
  - `chat-messaging` - Chat & Messaging Platforms
  - `hosted-push` - Hosted Push Services & Apps
  - `email-gateways` - Email & Transactional Mail
  - `sms-voice` - SMS, Voice & Telephony Gateways
  - `protocols-brokers` - Protocols & Message Brokers
  - `incident-on-call` - Incident & On-Call Management
  - `routers-libraries` - Notification Routers & Libraries
- `scripts/validate.py` - validates frontmatter and required sections on every service page.
- `scripts/generate_readme.py` - regenerates service lists and nav.
- `overrides/main.html`, `docs/stylesheets/extra.css`, `docs/javascripts/directory.js` - Zensical
  theme, cards, badges, and client-side directory filtering.
- `ROADMAP.md` - checklist of planned services (optional to update in PRs; leaving it alone
  avoids conflicts between concurrent PRs).

## Adding or editing a service

1. Place one file at `docs/<category>/<slug>.md` matching `^[a-z0-9]+(-[a-z0-9]+)*\.md$`.
2. Include all required YAML frontmatter fields:

   ```yaml
   title: "Service Name"
   description: "One-sentence neutral summary under 100 characters."
   url: "https://example.com/"
   docs_url: "https://example.com/docs/api"
   hosting: hosted # self-hosted | hybrid | hosted | library | protocol (or [type, library])
   auth: "API Token"
   license: "Proprietary" # SPDX identifier or Proprietary
   tags:
     - saas
     - http-api
   ```

3. Enforce these rules strictly:
   - `description`: under 100 characters and must end with a period.
   - `url` and `docs_url`: verified official `https://` URLs (never guess URLs).
   - `hosting`: one of `self-hosted`, `hybrid`, `hosted`, `library`, `protocol`. A two-item
     list of distinct values is allowed **only** when one value is `library` (for example,
     `[self-hosted, library]` for Apprise). Keep hybrid services as plain `hybrid` — the UI
     already includes them under `Self-hosted` and `Hosted` filters.
   - Required body sections: `## Key features`, `## Authentication and integration`, `## Links`.
   - Neutral, factual tone with no marketing adjectives ("best", "leading", "powerful", etc.).
   - No raw HTML in Markdown (`.markdownlint.json` MD033 only allows `<br>`).

## Do not edit in PRs

- Blocks between `<!-- services:start -->` and `<!-- services:end -->` in `README.md` and
  `docs/<category>/index.md`.
- The `# nav:start` ... `# nav:end` block in `zensical.toml`.

Do **not** commit changes to those generated files in contributor PRs — GitHub Actions
(`.github/workflows/sync-indexes.yml`) regenerates and commits them on merge to `main`, and
CI/Pages run `python scripts/generate_readme.py` automatically during builds. Only run
`python scripts/generate_readme.py` manually when previewing locally or modifying the
generator script itself (and restore the generated files before committing a service PR).

## Theme notes

- `overrides/main.html` renders category cards, the filterable home directory, and per-service
  metadata cards directly from `nav.items` and frontmatter.
- Badge hierarchy in `docs/stylesheets/extra.css`: `self-hosted` (solid teal, highest emphasis),
  `hybrid` (sky blue), `library` (amber/yellow), `protocol` (dashed violet), `hosted` (neutral).
- Keep `navigation.sections` disabled in `zensical.toml` so sidebar categories stay collapsible.

## Required checks before finishing

```sh
python scripts/validate.py
npx --yes markdownlint-cli2@0.18.1
zensical build --clean --strict
```

If you ran `python scripts/generate_readme.py` to preview the new entry in the nav locally,
revert the generated file diffs (`README.md`, `docs/*/index.md`, `zensical.toml`) before
committing a service PR.

## Pull requests

- Fill out `.github/PULL_REQUEST_TEMPLATE.md` and disclose any maintainer affiliation.
- Prefer one service per PR (or a small, clearly related batch).
