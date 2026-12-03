# Project Context — PAWS Buddy

## Project overview
**PAWS Buddy** is an edge-native AI vision inference and pet training microservice. It processes video feeds (live webcams or evaluation video clips) to:
- Detect pets (dogs and proxy classes) using YOLOv8.
- Validate subject position against a bounding frame safe margin (default 10% edge padding).
- Extract dominant coat color using K-Means clustering.
- Track velocity deadbands and pose persistence to evaluate posture stability (e.g., sitting for $\ge 300\text{ms}$).
- Drive an interactive training session state machine (`IDLE` -> `ACTIVE` -> `MARKED` / `EXPIRED`) to trigger hardware reward actions (e.g., ESP32 treat tosser).

## Technology stack
- **Language**: Python 3.12+
- **Package Manager**: `uv` (`pyproject.toml`, `uv.lock`)
- **Web Framework**: FastAPI + Uvicorn
- **Computer Vision / ML**: Ultralytics YOLOv8 (`yolov8n.pt`), OpenCV (`opencv-python`), NumPy, scikit-learn (K-Means)
- **Validation**: Pydantic v2
- **Containerization**: Docker, Docker Compose (`Dockerfile`, `Dockerfile.jetson`, `docker-compose.yml`)

## High-Level Architecture
- **API & Session Layer** ([src/paws_buddy/app.py](../../src/paws_buddy/app.py), [src/paws_buddy/routes.py](../../src/paws_buddy/routes.py)): Exposes REST endpoints (`/health`, `/reset`, `/session/cue`, `/session/status`, `/session/evaluate_frame`, `/predict`, `/stream/evaluate`) and manages the training session state machine.
- **Vision Pipeline** ([src/paws_buddy/pipeline.py](../../src/paws_buddy/pipeline.py), [src/paws_buddy/vision.py](../../src/paws_buddy/vision.py)): `PawsVisionPipeline` handles hardware device resolution (`mps` -> `cuda` -> `cpu`), YOLOv8 detection, framing margin checks, K-Means coat color extraction, kinematic smoothing, and AP-10K posture classification.
- **Schemas** ([src/paws_buddy/schemas.py](../../src/paws_buddy/schemas.py)): Pydantic v2 contracts (`VisionPayload`, `SessionState`, `CueRequest`, `CueEvaluationResponse`, `StreamBenchmarkReport`).

## Current State
- **Active Branch**: `phase-3-animal-pose-model`
- **Recent Commits**:
  - `27333d5`: Agent Skill | Agents skill update
  - `e3d5afb`: Sample video | Applied model classification in posture
  - `fb0e18f`: Feature - Phase 3 - Step 2.3 | Some level of optimizations
  - `318e976`: Feature - Phase 3 - Step 2.2 | Refactoring the application
  - `7a2ab52`: Feature - Phase 3 - Step 2.1 | Prediction fixing
- **Test Status**: No dedicated test directories (`test_directories: []`) detected in repository.

## Constraints & Steering Rules
- Manage all dependencies via `uv` (`pyproject.toml` and `uv.lock`).
- Enforce strict Python 3.12+ type annotations and Pydantic v2 schemas.
- Separate vision processing (`pipeline.py`) from HTTP API routing (`routes.py` / `app.py`).
- Preserve anonymous volume isolation (`/app/.venv`, `/app/__pycache__`) in Docker.

## Context handoff
Use this document as the entry point for new conversations, alongside [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) and [NEXT_STEPS.md](NEXT_STEPS.md).

## Documentation Index
- **Lifecycle Documents**:
  - [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) — Implementation phases, verification status, and milestones.
  - [PROJECT_CHANGELOG.md](PROJECT_CHANGELOG.md) — Dated record of significant changes and decisions.
  - [NEXT_STEPS.md](NEXT_STEPS.md) — Prioritized immediate plan and open questions.
- **Root Context Documents**:
  - [GEMINI.md](../../GEMINI.md) — Agent steering instructions, coding standards, and roadmap.
  - [project-map.md](../../project-map.md) — Directory layout and entry points.
  - [project-catalog.md](../../project-catalog.md) — Classes, schemas, endpoints, and dependencies.
  - [project-architecture.md](../../project-architecture.md) — System architecture, data flow, and state diagrams.
  - [skills.md](../../skills.md) — Operational developer sub-skills.
