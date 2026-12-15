# Shellui Skills

Official [Agent Skills](https://agentskills.io) for Shellui: config, CLI, SDK, and conventions for coding agents. Shellui is AI native.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE) [![skills.sh](https://skills.sh/b/shellui/skills)](https://skills.sh/shellui/skills)

Install a skill and your coding agent knows how to build with Shellui: the `shellui.config.json` format, the CLI, the SDK, naming, the house guidelines, and the [Model Context Protocol (MCP) server](https://shellui.com/mcp/). The skills stay small and link to [docs.shellui.com](https://docs.shellui.com), [shellui.com/guidelines](https://shellui.com/guidelines/), and the [brand kit PDF](https://shellui.com/brand-assets/shellui-brand-kit-v1.pdf) for depth.

## Install

Install the core skill for a Shellui project:

```bash
npx skills add shellui/skills --skill shellui
```

For PDFs and printed documents, install `print` and `shellui` together so the templates and reference are available locally:

```bash
npx skills add shellui/skills --skill print shellui
```

Add `-g` to install skills for every project on your machine. Install every skill in the repository, or list them before you choose:

```bash
npx skills add shellui/skills --all
npx skills add shellui/skills --list
```

Update installed skills with `npx skills update`. To install by hand, copy `skills/<name>/` into `.agents/skills/<name>/` or `.cursor/skills/<name>/`.

New to Shellui? Point your agent at [shellui.ai](https://shellui.ai) first. To work in your Shellui companies, connect `https://ai.shellui.com/mcp`. Setup is on [Shellui MCP](https://shellui.com/mcp/).

## Skills

All six skills are published on [skills.sh/shellui/skills](https://skills.sh/shellui/skills). The repository page groups them into Core, Guidelines and Print with [`skills.sh.json`](skills.sh.json).

| Skill | What it gives the agent |
| --- | --- |
| [`shellui`](skills/shellui/) | Config, CLI, SDK, frames and auth, naming, the brand kit print templates, and the MCP server at `https://ai.shellui.com/mcp` |
| [`print`](skills/print/) | PDFs and printed documents from the brand kit templates (report, letterhead, invoice, proposal, deck) |
| [`guidelines`](skills/guidelines/) | Index of the [Shellui guidelines](https://shellui.com/guidelines/), including [print.md](https://shellui.com/guidelines/print.md) and the [brand kit PDF](https://shellui.com/brand-assets/shellui-brand-kit-v1.pdf) |
| [`design-md`](skills/design-md/) | Fetches [design.md](https://shellui.com/design.md) before composing a page |
| [`writing-guidelines`](skills/writing-guidelines/) | Fetches the [writing guide](https://shellui.com/guidelines/writing/) and reviews prose |
| [`web-design-guidelines`](skills/web-design-guidelines/) | Fetches the [web design guide](https://shellui.com/guidelines/web-design/) and reviews UI |

Install any skill by name:

```bash
npx skills add shellui/skills --skill shellui
npx skills add shellui/skills --skill print
npx skills add shellui/skills --skill guidelines
npx skills add shellui/skills --skill design-md
npx skills add shellui/skills --skill writing-guidelines
npx skills add shellui/skills --skill web-design-guidelines
```

### Which skill to install

- Build, run or ship a Shellui project: install `shellui`.
- Make a PDF or printed document: install `print` and `shellui`. The print templates live in `shellui`.
- Write, review or restyle Shellui pages: install `guidelines`, `design-md`, `writing-guidelines` and `web-design-guidelines`.

`print` reads the templates in [`shellui`](skills/shellui/). The guideline skills are thin wrappers. The handbooks live in [shellui/website](https://github.com/shellui/website) under `content/guidelines/`.

## Contributing

- Keep skills small. Prefer bullets and link to the docs for depth.
- Guideline skills fetch public URLs. Do not paste handbook bodies here.
- When the CLI, the SDK or the config changes, update the matching skill and bump its `metadata.version` and `CHANGELOG.md`.
- When a guideline version changes on shellui.com, bump the wrapper `metadata.version` to match.
- Add new skills under `skills/<name>/` with a valid `SKILL.md`, update `skills.sh.json` groupings and the skills table in this README, and note catalog changes in [CHANGELOG.md](CHANGELOG.md).

### Pull request checks

GitHub Actions validates each skill with the Agent Skills reference validator, checks relative Markdown links and `skills.sh.json` in the repository, and runs Cisco's local static and behavioral security analyzers on the checked-out skill directories. Findings rated high or critical fail the job. The job uses no secrets and does not install skills into an agent or open their external links.

Run the same checks locally with [uv](https://docs.astral.sh/uv/):

```bash
uvx --python 3.12 --from cisco-ai-skill-scanner==2.3.2 skill-scanner scan-all skills \
  --recursive --use-behavioral --fail-on-severity high \
  --format table --format json --output-json /tmp/shellui-skill-scan.json
uv run --python 3.12 scripts/check-skills.py --scan-report /tmp/shellui-skill-scan.json
```

This is a pre-merge check, not the hosted skills.sh audit. Relative links to sibling skills are checked in the repository; they may still require installing the sibling skill separately. Live documentation, fonts, and other external resources can change without a PR here. Keep security rules in the skill itself, use external documentation as reference data, and pin any external executable dependency to a reviewed version. Review live first-party handbooks in their source repository.

## Shellui projects

| Project | What it does |
| --- | --- |
| [shellui](https://github.com/shellui/shellui) | The shell, CLI and SDK |
| [admin](https://github.com/shellui/admin) | Administration app inside the shell |
| [files](https://github.com/shellui/files) | File explorer for storage-service |
| [identity-service](https://github.com/shellui/identity-service) | Sign-in, companies and tokens |
| [storage-service](https://github.com/shellui/storage-service) | File storage |
| [hosting-service](https://github.com/shellui/hosting-service) | Deploys and serves Shellui apps |
| [email-service](https://github.com/shellui/email-service) | Templates and sends email |
| [ai-service](https://github.com/shellui/ai-service) | MCP server. Clients connect at `https://ai.shellui.com/mcp` |
| [skills](https://github.com/shellui/skills) | Agent Skills for coding agents |
| [playground](https://github.com/shellui/playground) | Live demo of the shell |

## License

[MIT](LICENSE)
