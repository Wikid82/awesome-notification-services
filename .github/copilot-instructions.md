# GitHub Copilot Instructions

Follow [AGENTS.md](../AGENTS.md) as the single source of truth for this repository.

- Add services under the 8 existing `docs/<category>/<slug>.md` folders using the required YAML frontmatter (`hosting` enum or `[type, library]`, `description` < 100 chars ending with a period, verified `https://` URLs) and neutral tone.
- Never hand-edit generated blocks between `<!-- services:start -->` / `<!-- services:end -->` or `# nav:start` / `# nav:end`; run `python scripts/generate_readme.py`.
- Run `python scripts/validate.py`, `python scripts/generate_readme.py --check`, `npx --yes markdownlint-cli2@0.18.1`, and `zensical build --clean --strict` before opening a PR.
