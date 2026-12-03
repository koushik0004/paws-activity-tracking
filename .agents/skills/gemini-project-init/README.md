# gemini-project-init

An expanded Gemini CLI skill for initializing and maintaining evidence-based project context.

## Install

Extract this folder into your repository's existing skill location. Based on the current MDA repository map, the expected path is:

`.agents/skills/gemini-project-init/`

If your actual Gemini CLI setup uses a different skill directory, preserve that configured location. Do not create a second competing copy.

## Use

Invoke the skill using its description or existing trigger (`/init`, `gemini-project-init`). Ask for specific workflows such as:

- `sync context`
- `capture project progress`
- `refresh next steps`
- `record this defect resolution`
- `prepare a context handoff for a new chat`

## Helper scripts

From the repository root:

```bash
python .agents/skills/gemini-project-init/scripts/collect_project_state.py --root .
python .agents/skills/gemini-project-init/scripts/validate_context.py --root .
```

The collector is read-only. It does not run tests, inspect source contents, or read secrets.

## Documents managed

Existing: `GEMINI.md`, `project-map.md`, `project-catalog.md`, `project-architecture.md`, `skills.md`.

Lifecycle: `PROJECT_CONTEXT.md`, `PROJECT_PROGRESS.md`, `PROJECT_CHANGELOG.md`, `NEXT_STEPS.md`.

The skill must preserve existing user-authored content and verify repository facts before recording them.
