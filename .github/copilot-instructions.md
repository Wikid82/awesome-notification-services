# GitHub Copilot Instructions

Follow [AGENTS.md](../AGENTS.md) as the single source of truth for this repository.

- Add services under the 8 existing `docs/<category>/<slug>.md` folders using the required YAML frontmatter (`hosting` enum or `[type, library]`, `description` < 100 chars ending with a period, verified `https://` URLs) and neutral tone.
- Never edit or commit generated blocks between `<!-- services:start -->` / `<!-- services:end -->` (`README.md`, `docs/*/index.md`) or `# nav:start` / `# nav:end` (`zensical.toml`) — CI regenerates them automatically on merge to `main`.
- Run `python scripts/validate.py`, `npx --yes markdownlint-cli2@0.18.1`, and `zensical build --clean --strict` before opening a PR.
