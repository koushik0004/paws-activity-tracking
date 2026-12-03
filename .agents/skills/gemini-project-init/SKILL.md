---
name: gemini-project-init
description: Initialize, inspect, generate, and maintain project context documentation for a local repository. Use when initializing a project, synchronizing architecture, capturing implementation progress, recording decisions or defects, or planning next development steps.
---

# Skill: gemini-project-init

## Purpose

Create and maintain a reliable, evidence-based project knowledge base for Gemini CLI. This skill owns repository context and project-state documentation. It complements (and does not replace) `repository-assistant`, which owns code investigation, QA, and defect-fixing workflows.

## Core principles

1. **Inspect before writing.** Read the repository and existing context files before changing anything.
2. **Preserve user content.** Never replace custom steering rules or erase useful documentation. Make targeted edits.
3. **Evidence over assumptions.** Distinguish verified implementation, tested behavior, planned work, and inference.
4. **No false completion claims.** A file or function existing does not prove the feature works. Tests are "passed" only when actually run and successful.
5. **Keep documents focused.** Avoid copying the same detailed content into multiple files. Use links between documents.
6. **Protect secrets.** Never include credentials, tokens, private keys, `.env` values, or sensitive customer data in generated documents or reports.
7. **Respect scope.** Do not modify application source code when the user asks only to generate or synchronize project documentation.
8. **Ask before destructive or broad changes.** If a document requires a substantial rewrite or evidence is ambiguous, present the proposed change and ask first.

## Documentation ownership

The repository root is the default destination for existing project documentation.
Lifecycle documents must be stored under `docs/project-artifacts/`.
Create this directory if it does not exist.

### Canonical lifecycle document paths

All lifecycle workflows must use these paths:

- `docs/project-artifacts/PROJECT_CONTEXT.md`
- `docs/project-artifacts/PROJECT_PROGRESS.md`
- `docs/project-artifacts/PROJECT_CHANGELOG.md`
- `docs/project-artifacts/NEXT_STEPS.md`

Do not create these lifecycle documents in the repository root.

When linking from `PROJECT_CONTEXT.md`:
- Use sibling-relative paths for lifecycle documents.
- Use `../../` for root-level documents such as `GEMINI.md`,
  `project-map.md`, `project-catalog.md`, and `skills.md`.

### Existing documents (retain and maintain)

- `GEMINI.md`: persistent agent steering instructions, coding standards, security rules, and links to project documentation. Keep roadmap/status details out of this file unless they are stable instructions.
- `project-map.md`: directory structure, entry points, and directory responsibilities.
- `project-catalog.md`: important modules, classes, functions, tools, and dependencies.
- `project-architecture.md`: architecture, component responsibilities, integration boundaries, and data flows.
- `skills.md`: repository-specific operational skills and their triggers/workflows.

### Project lifecycle documents (create and maintain)

- `PROJECT_CONTEXT.md`: concise project snapshot and navigation index. It should summarize purpose, scope, stack, architecture at a high level, current state, constraints, and links to the other documents. It is the entry point for a new AI conversation.
- `PROJECT_PROGRESS.md`: implementation phases, completed/in-progress/blocked/planned work, verification status, and current milestone.
- `PROJECT_CHANGELOG.md`: dated, append-oriented record of significant implementation changes, defect resolutions, decisions, and verification evidence.
- `NEXT_STEPS.md`: prioritized immediate plan, dependencies, acceptance criteria, and open questions. Keep it actionable and short.

Use the exact filenames above unless the user requests a different convention. Templates are available in `templates/`; adapt them to the actual repository rather than leaving generic placeholders.

## Workflow selection

Choose the smallest workflow matching the user's request.

### Workflow A — Initialize project (`/init` or "initialize project context")

1. Inspect root files, source tree, dependency manifests, entry points, tests, and existing documentation.
2. Run `python .agents/skills/gemini-project-init/scripts/collect_project_state.py --root .` if available. If the skill is installed elsewhere, use its actual path.
3. Read `GEMINI.md`, `project-map.md`, `project-catalog.md`, `project-architecture.md`, and `skills.md` if present.
4. Generate or update the five existing documents, preserving custom content.
5. Generate the four lifecycle documents using the templates and evidence gathered.
6. Add links among documents; avoid duplicating large catalogs or diagrams.
7. Validate internal links, headings, paths, and consistency.
8. Summarize created/updated files and call out unknowns.

### Workflow B — Synchronize repository context (`context-sync` or "sync context")

1. Inspect `git status --short`, staged/unstaged diffs, recent commits, and changed paths. Do not assume a clean worktree.
2. Inspect relevant new, modified, renamed, or deleted source files.
3. Update `project-map.md` for structural changes.
4. Update `project-catalog.md` for meaningful public classes, functions, tools, and dependencies.
5. Update `project-architecture.md` only when architecture or data flow changed.
6. Update `PROJECT_CONTEXT.md` if the project summary or current state changed.
7. Do not mark progress complete solely because a commit exists.
8. Show a concise summary of documentation changes.

### Workflow C — Capture implementation progress (`project-progress`)

1. Read `PROJECT_CONTEXT.md`, `PROJECT_PROGRESS.md`, `NEXT_STEPS.md`, `GEMINI.md`, and relevant planning/issues.
2. Inspect code and tests relevant to each reported milestone.
3. Classify each item as:
   - `DONE — verified`: implementation inspected and required tests/checks actually passed.
   - `IMPLEMENTED — not verified`: implementation appears present but tests/checks were not run or are incomplete.
   - `IN PROGRESS`: partially implemented.
   - `BLOCKED`: cannot proceed due to a stated dependency or issue.
   - `PLANNED`: explicitly planned but not implemented.
   - `UNKNOWN`: insufficient evidence.
4. Record evidence: paths, symbols, test commands/results, commit references, or user-confirmed decisions.
5. Update progress without inventing dates, owners, estimates, or completion status.
6. Keep historical outcomes in `PROJECT_CHANGELOG.md`; keep current status in `PROJECT_PROGRESS.md`.

### Workflow D — Plan next development steps (`project-planning`)

1. Read the current context, progress, changelog, open issues/TODOs, and relevant source code.
2. Separate user-approved plans from AI recommendations.
3. Propose a small ordered list of next tasks with rationale, dependencies, and acceptance criteria.
4. Mark uncertain recommendations as `Proposed`, not `Committed`.
5. Do not silently rewrite the user's roadmap or claim approval.
6. Update `NEXT_STEPS.md` only when requested or when the user explicitly asks to refresh the plan.

### Workflow E — Record a change or defect resolution (`project-changelog`)

1. Obtain the defect/change description, root cause, files changed, and test evidence.
2. Inspect the actual diff and test output where available.
3. Record only verified facts. If a test was not run, say `Not run`.
4. Append a dated entry to `PROJECT_CHANGELOG.md`; do not rewrite historical entries.
5. Update `PROJECT_PROGRESS.md` and `NEXT_STEPS.md` only if the current status or plan changed.
6. Update `project-architecture.md` only if a durable architectural decision or behavior changed.

### Workflow F — Generate a context handoff

When the user wants to continue work in another chat or a Temporary Chat:

1. Read `PROJECT_CONTEXT.md`, `PROJECT_PROGRESS.md`, `NEXT_STEPS.md`, and the latest relevant changelog entries.
2. Identify the defect/task-specific source files, logs, and tests that must accompany the handoff.
3. Produce a compact handoff containing:
   - Project objective and stack
   - Current milestone and verified progress
   - Relevant architecture/components
   - Current task or defect and expected behavior
   - Exact error/logs and relevant files
   - Constraints and decisions
   - What has already been tried
   - Requested next action
4. Do not include secrets or unrelated project history.
5. Explain that code files and logs may also need to be attached; Markdown context alone is not a substitute for source evidence.

## Existing operational sub-skills to preserve

Continue supporting the existing capabilities from the previous version:

- `context-sync`: incrementally update project map/catalog after structural or dependency changes.
- `generate-code-flow`: trace code and produce Mermaid sequence/flow diagrams with file references.
- `amend-context-doc`: make targeted updates to architectural decisions and stable steering rules.

Do not delete or rename these capabilities when updating `skills.md`.

## Helper scripts

The package includes:

- `scripts/collect_project_state.py`: read-only collection of Git state, project tree, dependency-manifest names, likely entry points, and test directories. It emits JSON to stdout.
- `scripts/validate_context.py`: lightweight validation of required lifecycle documents and key headings.

Scripts are advisory evidence collectors. Always inspect their output and verify important facts directly before writing documentation.

## Safety and execution

- The collection script is read-only and does not execute project tests or application code.
- Never print `.env`, secret files, private keys, credential files, or environment variable values.
- Do not scan dependency caches, virtual environments, build outputs, `.git`, or generated directories as source.
- Do not run expensive or destructive commands without user approval.
- Before writing, identify the exact files to create/update.
- After writing, show a concise diff-oriented summary and list unresolved unknowns.

## Output expectations

For every documentation task, report:
1. Files created.
2. Files updated.
3. Evidence used.
4. Unknowns or items needing user confirmation.
5. Validation performed (and what was not performed).
