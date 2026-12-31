# Contributing

Thanks for helping to improve this list! Entries should be neutral, factual and useful to
someone evaluating notification and alerting services.

## Adding a service

1. **Pick a category** folder under `docs/`:
   `self-hosted-push`, `chat-messaging`, `hosted-push` (hosted push), `email-gateways`, `sms-voice`,
   `protocols-brokers`, `incident-on-call`
   or `routers-libraries`. To propose a new category, open an issue first.
2. **Create one file** named after the service, using a lowercase hyphenated slug, for
   example `docs/self-hosted-push/ntfy.md`.
3. **Copy the template** below and fill in every field.
4. **Run the scripts** to validate your page and refresh the indexes:

   ```sh
   pip install -r requirements.txt
   python scripts/validate.py
   python scripts/generate_readme.py
   ```

5. **Optionally preview** the site with `zensical serve`.
6. Open a pull request and complete the PR template.

## Pre-commit hooks (optional)

The repository uses [lefthook](https://lefthook.dev) to run the generator, the validator and
markdownlint on staged files. Install it, then run `lefthook install` once in your clone.

## Page template

```markdown
---
title: "Service Name"
description: "One-sentence neutral summary under 100 characters."
url: "https://example.com/"
docs_url: "https://example.com/docs/api"
hosting: hosted # self-hosted | hybrid | hosted | library | protocol (or [type, library])
auth: "API Token" # e.g. Webhook URL, API Token, SMTP, Bot Token
license: "Proprietary" # SPDX identifier or Proprietary
tags:
  - saas
  - http-api
---

# Service Name

Short overview of what the service is.

## Key features

- Delivery capability one
- Delivery capability two

## Authentication and integration

How requests are authenticated and how to integrate.

## Links

- [Official site](https://example.com/)
- [API / webhook documentation](https://example.com/docs/api)
```

## Guidelines

- `hosting` must be one of `self-hosted`, `hybrid`, `hosted`, `library` or `protocol`. A
  two-item list is only allowed when one of the values is `library` (for example,
  `[self-hosted, library]` for a library that also ships a self-hosted server).
- Use objective language. Avoid marketing phrases such as "best", "leading" or "powerful".
- Use verified `https://` URLs pointing at the official site and official API or webhook docs.
- Include only services that are actively usable. Mention the project status if it is
  deprecated, archived or in maintenance mode.
- **Disclose affiliation.** If you work on, maintain or are paid by the service, say so in
  the PR. Maintainers may also add a disclosure note to the entry.
- Do not edit the generated blocks between `<!-- services:start -->` and
  `<!-- services:end -->` or the `nav` block in `zensical.toml`. Run
  `python scripts/generate_readme.py` instead.

## Checks

Pull requests run Markdown lint, frontmatter validation, an index sync check, a link check
and a strict site build. To lint locally: `npx markdownlint-cli2`.
