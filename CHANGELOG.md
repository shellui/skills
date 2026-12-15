# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/)
and this project adheres to [Semantic Versioning](http://semver.org/).

Individual skills also keep their own changelogs under `skills/<name>/CHANGELOG.md`.

<!---
## [Unreleased] - yyyy-mm-dd

### ✨ Feature - for new features
### 🛠 Improvements - for general improvements
### 🚨 Changed - for changes in existing functionality
### ⚠️ Deprecated - for soon-to-be removed features
### 📚 Documentation - for documentation update
### 🗑 Removed - for removed features
### 🐛 Bug Fixes - for any bug fixes
### 🔒 Security - in case of vulnerabilities
### 🏗 Chore - for tidying code

See for sample https://raw.githubusercontent.com/favoloso/conventional-changelog-emoji/master/CHANGELOG.md
-->

## [Unreleased]

### 📚 Documentation

- Recommend installing `print` and `shellui` together for local templates.
- Correct the Shellui CLI’s Node.js requirement and sync design, writing, and web design wrapper metadata with their published handbooks.

### 🔒 Security

- Pin the tiny SDK’s no-bundler CDN example to an exact version.

## [1.5.2] - 2026-12-15

### 📚 Documentation

- README lists the install command for every skill, links the skills.sh repository page, and says which skills to install for a task
- Add `skills.sh.json` to group the skills.sh repository page into Core, Guidelines and Print

### 🏗 Chore

- `scripts/check-skills.py` validates `skills.sh.json` and the skills it references

## [1.5.1] - 2026-12-15

### 🔒 Security

- [`shellui`](skills/shellui/) skill 1.3.1: keep authentication out of model context, treat retrieved content as data, and require explicit authorization for state changes.

## [1.5.0] - 2026-11-26

### ✨ Feature

- [`shellui`](skills/shellui/) skill 1.3.0: `references/mcp.md` for `https://ai.shellui.com/mcp`, read when the task needs live Shellui data

### 📚 Documentation

- README tagline says Shellui is AI native. The `shellui` row names the MCP server. The project list adds ai-service: clients connect at `https://ai.shellui.com/mcp`

## [1.4.0] - 2026-11-10

### ✨ Feature

- [`print`](skills/print/) skill 1.0.0: standalone skill for Shellui PDFs and printed documents. It points at the shellui templates and `references/print.md`

### 📚 Documentation

- README lists `print`, with an install example, and names the brand kit print templates on the `shellui` row

## [1.3.0] - 2026-11-10

### ✨ Feature

- [`shellui`](skills/shellui/) skill 1.2.0: agent-readable brand kit and section 8 print templates. A PDF starts from the matching template
- [`guidelines`](skills/guidelines/) skill 1.1.0: print row links the brand kit PDF, print.md, and the shellui templates

### 📚 Documentation

- README links the brand kit PDF and print.md from the skills table

## [1.2.0] - 2026-10-24

### ✨ Feature

- [`shellui`](skills/shellui/) skill 1.1.0: app frames, token exchange, task routing table

### 🏗 Chore

- Changelog template uses hyphens instead of en dashes

## [1.1.0] - 2026-09-15

### ✨ Feature

- Guideline skills that fetch public handbooks from https://shellui.com/guidelines/:
  - [`guidelines`](skills/guidelines/) (v1.0.0) parent index
  - [`design-md`](skills/design-md/) (v1.2.0) → https://shellui.com/design.md
  - [`writing-guidelines`](skills/writing-guidelines/) (v1.0.0) → https://shellui.com/guidelines/writing.md
  - [`web-design-guidelines`](skills/web-design-guidelines/) (v1.1.0) → https://shellui.com/guidelines/web-design.md

### 📚 Documentation

- README documents the guidelines hub and how catalog skills relate to shellui.com / `shellui/website`

## [1.0.0] - 2026-08-25

### ✨ Feature

- Catalog repository for Shellui Agent Skills
- Initial [`shellui`](skills/shellui/) skill (v1.0.0): naming rules (`shellui` / `Shellui`), SDK overlays, config/CLI, and SDK vs tiny
