# Next Steps — PAWS Buddy

## Current objective
Establish automated test coverage for the modularized `src/paws_buddy/` package and integrate ESP32 hardware reward dispatch.

## Next recommended task
1. **Add Unit & Integration Test Suite**
   - *Goal*: Add unit tests for `PawsVisionPipeline` and `src/paws_buddy/vision.py` math/classification functions, plus integration tests using synthetic or sample video clips (`data/`).
   - *Acceptance Criteria*: `tests/` directory created and passing via `uv run pytest`.

## Prioritized backlog (from `GEMINI.md` Roadmap)
2. **Connect ESP32 Hardware Trigger Dispatch**
   - *Goal*: Implement webhook or MQTT treat tosser trigger dispatch from `/session/evaluate_frame` when `trigger_esp32_toss` is `True`.
   - *Acceptance Criteria*: Configurable ESP32 endpoint/broker via environment variables and verified dispatch logic.
3. **Multi-Frame Pose Estimation Enhancements**
   - *Goal*: Extend pose estimation beyond single-frame kinematics/AP-10K heuristics to robust multi-frame canine action classification.

## Open Questions
- Which transport protocol (HTTP webhook vs. MQTT) is preferred for the ESP32 treat tosser integration?
- Are there specific target FPS/latency thresholds for Jetson (`Dockerfile.jetson` / `export_tensorrt.py`) vs. macOS MPS?
