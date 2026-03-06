### Fire Command Trainer README

**Fire Command Trainer** is a deterministic simulation and training toolkit for incident commanders. Define SOPs, generate randomized residential fire scenarios, run automated crews, and evaluate outcomes with replayable event logs and analytics. The project is intended for trainers, researchers, and developers who want to prototype and validate tactics, SOPs, and logistics (tanker shuttles, hydrant gaps, apparatus placement) in a reproducible environment.

> See the [design doc](docs/design.md) for more info on what the project does, what it looks, and why it's being made
>
> and the [architecture doc](docs/architecture.md) for tech stack and how it works

---

### Project status and goals

- **Status** — Early prototype phase. Core simulation and SOP concepts defined; roadmap and module layout established.  
- **Primary goal** — Enable commanders to practice time‑critical decision making, resource placement, and SOP validation across varied rural and residential scenarios.  
- **Training value** — Model logistics constraints and apparatus placement consequences so users learn operational tradeoffs that affect survivability and property loss.  
- **Long term** — Rich desktop UI for SOP authoring and AAR, headless batch validation, optional engine viewer (Godot/Unity), and shareable scenario/SOP libraries.
---

#### Design Risks and mitigations

- **Performance** — Python may be slow for high‑resolution grids or large batch runs. Mitigate by profiling, isolating hot paths, and using Cython/Numba or a compiled batch runner if needed.  
- **UI complexity** — invest early in a stable event schema and snapshots so UIs can be rebuilt without touching simulation logic.  
- **Authoring UX** — provide both text and visual SOP modes to accommodate technical and non‑technical users.

---


### Quickstart for testers and contributors
TODO for after there is something to test, play with, and contribute to
---

### Roadmap and areas

- **Prototype simulation loop**  
  - Deterministic tick loop, minimal room geometry, single ignition, simple spread model, JSONL event logging, Pygame debug viewer.  
- **Water logistics and apparatus placement**  
  - Tanker shuttle cycle, dump tank mechanics, based on given SOP
  - hose lay time penalties, apparatus placement effects on reach/time
  - ability to change in real time durting simulation from human API 
- **SOP execution and simple bots**  
  - Behavior tree runner, YAML SOP loader, example SOP that moves a crew and applies water
  - real time override API for human commands.  
- **Procedural building generator**  
  - Grid generator with rooms, doors/windows, stairs, fuel load model, export to scenario YAML.
- **UI web editors and AAR viewing**  
  - SOP editor (Monaco/CodeMirror + visual tree), scenario manager, AAR/replay viewer with timeline and heatmap, packaged desktop app (Electron/Tauri).
- **Batch runner and analytics (ongoing)**  
  - Headless runner for N runs, aggregated metrics export (SQLite/CSV), AAR generator for batch results.
---

### Determinism testing and reproducibility

- **Single seeded RNG** passed to all modules; seed stored with every run.  
- **Fixed timestep** simulation loop; simulation time separated from wall clock.  
- **Event sourcing**: append‑only JSONL event stream for replay and logging.
- **Run metadata** saved with each run: seed, scenario YAML, SOP YAML, code version.
---

### UX and integration notes

- **AAR and replay** consume JSONL; UI must support scrubbing, event filtering, and heatmap opacity. Replay logic lives in the UI so the simulator remains headless.  
- **Local file access**: prototype with browser File Picker; package with Electron or Tauri to enable direct read/write and CLI invocation.  
- **Minimal desktop UI**: YAML editor, file browser, Run/Test command, recent runs list, and AAR viewer link.

---

### Data formats and storage

- **Scenario and SOP** — YAML files (human editable).  
- **Event log** — JSONL, one event per line with `time`, `event`, `actor`, and `params`.  
- **Run metadata** — JSON with `run_id`, `seed`, `scenario`, `sop`, `version`.  
- **Aggregated metrics** — SQLite for local indexed queries; CSV exports for sharing.

---

### Contribution and development workflow
TODO as project matures

---

### Immediate todos and areas for expansion

- **MVP tasks**  
  - Implement deterministic tick loop and JSONL event logging.  
  - Create minimal Pygame viewer for visual validation.  
  - Implement a simple behavior tree runner and YAML SOP loader.  
  - Add a basic scenario YAML and a sample SOP.  
- **Short term enhancements**  
  - Add procedural grid generator and export to YAML.  
  - Implement tanker shuttle and hose lay penalties.  
  - Build a simple React web editor with Monaco for YAML validation (browser File Picker first).  
- **Medium term**  
  - Package web UI with Electron for local file access and CLI invocation.  
  - Implement AAR replay UI with timeline and heatmap overlays.  
  - Add SQLite schema and export utilities for aggregated metrics.  
- **Long term**  
  - Optional Godot/Unity viewer that consumes JSONL for richer visualization.  
  - Cloud batch runner and optional Postgres/Timescale integration for large scale analytics.

---

### How to test and validate locally
TODO as project matures

---

### License and governance

- **License** — MIT
---
