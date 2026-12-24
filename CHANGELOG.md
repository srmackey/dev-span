# Changelog

All notable changes to DevSpan are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.3.2] - 2026-12-23

### Changed

- The router rule tells agents to save a gotcha when the user corrects them or an assumption about a component or repo turns out wrong, and to say what they saved. If you installed the router rule, run the install pass again to pick this up.

## [0.3.1] - 2026-12-22

### Fixed

- `suggest_task_links` finds related notes from an ordinary task description. It used to look for the task's whole text as one exact phrase, so it almost always returned nothing. Results are ranked best match first with a `score`, and skip unedited starter notes and notes already covered by a whole-entity link.

## [0.3.0] - 2026-12-21

### Added

- `get_task_pack` and the `pack://task/{slug}` resource show when each linked note was last written, and when an import was fetched. The task's own notes carry the same dates in `get_task_pack`.

### Changed

- The server instructions and the router rule tell agents to check component and repo notes against the code before relying on them, and to fix a wrong note in the same task. Governance is still followed as rules. If you installed the router rule, run the install pass again to pick this up.

## [0.2.1] - 2026-10-08

### Changed

- The lineage note no longer says the v1 repository is archived. That repository is still public. This project remains the active implementation.
- `always_include` holds any ref. A governance ref is the usual case. DESIGN had described the list as governance-only.

## [0.2.0] - 2026-10-08

### Added

- Security policy: how to report a vulnerability, and what the local process can touch.
- The tool list and each tool's side effects live in `docs/tools.md`. The README states the trust boundary.

### Changed

- **Install reads `platforms.yaml`.** The procedure is `install/README.md`. One server block is upserted into each enabled host. The host file, the format, and the key come from the stored definition. With no environment file, user-global host config is not edited. The router body that ships is the `.mdc` file only.
- **Add, remove, and a moved checkout use that same pass.** Add puts the name on `enabled` and runs the pass for each installed public product. Remove lists this product's key and, on an `.mdc` host, `devspan-router.mdc`. The dry run writes nothing. The real remove deletes only those. A moved checkout runs the pass again with the current path.
- Each tool sets read-only, destructive, idempotent, and open-world hints. None are open to the network.
- Renamed the product from ContextForge to DevSpan. Package, CLI, and MCP id are `devspan`. Store is `~/.devspan/` (override `DEVSPAN_HOME`). GitHub: [srmackey/dev-span](https://github.com/srmackey/dev-span).
- Public docs now follow the product triple: [DESIGN.md](DESIGN.md) is the structure, this file is what moved, [README.md](README.md) is the draw. Contributor method files live under `_system/` and are not shipped.

## [0.1.0] - 2026-07-17

### Added

- Local FastMCP server over stdio, `uv run contextforge`.
- Four peer entity types: Component, Repo, Task, Governance. Markdown under `~/.contextforge/` is the source of truth; SQLite + FTS5 is a rebuildable index.
- Ref grammar `type:slug` and `type:slug/subtopic`. Globally unique aliases. `resolve_ref` for fuzzy lookup.
- `get_task_pack` with governance cascade and optional FTS focus-mode (`dropped` lists filtered subtopics).
- `suggest_task_links` over the component `uses` graph.
- `import_content` / `refresh_source` / `list_stale_sources` for snapshots fetched elsewhere. `external_refs` as pointers only.
- `bind_workspace` / `get_current_workspace` instead of an MCP Roots handshake.
- Persistent rotating log at `~/.contextforge/logs/contextforge.log`. `tail_logs` inside the server.
- Storage test suite (entities, aliases, links, graph, delete, reindex, search, subtopics, task packs).
