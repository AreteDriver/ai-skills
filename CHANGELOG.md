# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Experimental bounded-agent-execution workflow for scoped harness execution,
  independent verification, and recoverable pause/resume.
- Experimental memory-provider-qualification workflow for installed-source
  identity, retrieval relevance, freshness, isolation, and recovery pilots.
- Typed workflow interfaces, golden examples, and regression eval fixtures.

### Changed
- Test guidance preserves exact pytest node IDs, first failures, bounded reruns,
  commit identity, collection errors, and the limits of focused evidence.
- Handoffs preserve cross-host checkout identity, worker ownership, pending
  verification, budgets, and copyable commands.
- Memory and supervisor guidance separates retrieved context, deliberation,
  execution authority, and acceptance evidence.
- Regenerated the catalog and corrected repository identity and visible counts.

### Fixed
- Catalog generation sorts manifests independently of filesystem enumeration order.
- CI installs pytest before running installer integration tests in the eval job.
- Skill validation now handles BSD/macOS frontmatter extraction and recognizes
  nested eval fixture directories as supporting resources.
- Escaped quotes in the security hook's protected-config pattern so the hook
  parses and blocks quoted filenames; added four regression checks.

## [1.0.0] - 2026-02-14

### Added
- **Installer** (`tools/install.sh`) — CLI installer with `--persona`, `--agent`,
  `--bundle`, `--all`, `--list`, `--uninstall`, and `--symlink` support
- **Bundle presets** (`bundles.yaml`) — 5 curated skill collections:
  webapp-security, release-engineering, data-pipeline, full-stack-dev, claude-code-dev
- **Format checker** (`tools/format-check.sh`) — validates YAML syntax, markdown
  quality, shell syntax, CRLF line endings, and frontmatter consistency
- **Output schemas** for top 5 personas — `review_report.schema.yaml` (code-reviewer),
  `output.schema.yaml` (senior-software-engineer, software-architect,
  security-auditor, testing-specialist)
- **Golden examples** — 7 before/after review examples demonstrating correct
  severity calibration across code review, debugging, architecture, security
  audit, and test suite generation
- **Release engineering workflow** (`workflows/release-engineering/`) — 6-phase
  end-to-end release pipeline with WHY/WHAT/HOW framework
- **Pre-commit hook** (`hooks/pre-commit-format.sh`) — runs format and skill
  validation before commits
- **Expanded validator** — 3 new checks: agent registry metadata validation,
  schema.yaml structure verification, bundle reference resolution
- **CI improvements** — format checker added to GitHub Actions workflow with
  Python YAML support

### Changed
- Updated README with installer quickstart, bundle presets table, validation
  documentation, and release-engineering workflow
- Updated CLAUDE.md with new tooling conventions
- Registry updated to 55 skills (36 personas + 16 agents + 3 workflows)

## [0.1.0] - 2025-05-01

Initial release with 54 skills across personas, agents, and workflows.

### Added
- 36 persona skills across 6 categories (engineering, data, devops, claude-code,
  security, domain)
- 16 agent skills with typed schema.yaml interfaces
- 2 workflows (context-mapping, feature-implementation)
- Skill validator (`tools/validate-skills.sh`)
- Registry (`registry.yaml`) with central skill catalog
- 4 hook scripts (tdd-guard, no-force-push, protected-paths, tool-logger)
- Example quality-gate plugin
- GitHub Actions CI for skill validation
- Quickstart guide with before/after demos
