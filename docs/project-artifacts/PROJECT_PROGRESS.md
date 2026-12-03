# Project Progress — PAWS Buddy

## Current Milestone
- **Branch**: `phase-3-animal-pose-model`
- **Focus**: Modularizing `src/paws_buddy`, applying animal pose classification, and optimizing inference.

## Completed and verified
- None yet (no automated test suite has been run).

## Implementation Status

| Component / Feature | Status | Evidence |
| :--- | :--- | :--- |
| Core modular package (`src/paws_buddy/`) | `IMPLEMENTED — not verified` | `src/paws_buddy/app.py`, `routes.py`, `pipeline.py`, `vision.py`, `schemas.py` |
| Backward-compatible root shims (`app.py`, `pipeline.py`) | `IMPLEMENTED — not verified` | Root `app.py`, `pipeline.py` |
| AP-10K posture classification (`classify_ap10k_posture`) | `IMPLEMENTED — not verified` | `src/paws_buddy/vision.py`, commit `e3d5afb` |
| Training session state machine (`IDLE` -> `ACTIVE` -> `MARKED` / `EXPIRED`) | `IMPLEMENTED — not verified` | `src/paws_buddy/routes.py`, `src/paws_buddy/schemas.py` |
| Docker & Jetson containerization | `IMPLEMENTED — not verified` | `Dockerfile`, `Dockerfile.jetson`, `docker-compose.yml` |
| TensorRT export script | `IMPLEMENTED — not verified` | `export_tensorrt.py` |
| Automated unit & integration test suite | `PLANNED` | No `tests/` directory present (`test_directories: []`) |
| ESP32 hardware webhook / MQTT treat tosser dispatch | `PLANNED` | Listed in `GEMINI.md` roadmap |

## Verification Status
- **Automated Tests**: Not run (no test suite directory exists yet).
- **Sample Video Evaluation**: `outputs/local_stream_verified.mp4` exists in repository.

## Open questions
- See [NEXT_STEPS.md](NEXT_STEPS.md) for open architectural and hardware integration questions.
