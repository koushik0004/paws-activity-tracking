# Project context document schema

`PROJECT_CONTEXT.md` is the first document an AI assistant should read when entering this repository.

## Required sections

1. Project title and last-reviewed date (only use a real date).
2. Purpose and problem being solved.
3. Scope and key capabilities.
4. Technology stack (derive from manifests and actual code).
5. High-level architecture (brief; link to `project-architecture.md`).
6. Repository navigation (link to `project-map.md` and `project-catalog.md`).
7. Current milestone (link to `PROJECT_PROGRESS.md`).
8. Immediate priorities (link to `NEXT_STEPS.md`).
9. Development rules and verification commands (link to `GEMINI.md`).
10. Important constraints, risks, and known unknowns.
11. Context handoff instructions.

## Rules

- Keep this document concise (preferably 1–3 pages).
- Do not copy the full directory tree, symbol catalog, or architecture diagrams into it.
- Link to the canonical detailed document instead.
- Clearly label user-confirmed facts versus inferred observations when that distinction matters.
- Never include credentials or private data.
