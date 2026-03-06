# FTC architecture (tech stack) doc

### High‑level architecture
A deterministic, headless **Python simulation core** (fixed timestep, seeded RNG) produces an **append‑only event stream (JSONL)**; a modular **SOP/AI engine** (behavior trees + rule evaluator) subscribes to world state and issues action requests; lightweight **visual debug** (Pygame) reads the event stream for early validation; production UIs (SOP editor, scenario manager, AAR/replay, analytics) are implemented as local web apps packaged with Electron/Tauri and communicate with the simulator via local HTTP/WebSocket or by reading/writing files; a **headless batch runner** executes large validation runs and writes aggregated metrics to SQLite or CSV for export / transferability.
```markdown
                   +---------------------------+
                   |     YAML Config Files     |
                   |   (scenarios, SOPs, etc.) |
                   +-------------+-------------+
                                 |
                                 v
                     +-----------+-----------+
                     |     Python Modules    |
                     |-----------------------|
                     |  sim_core             |
                     |  sop_engine           |
                     |  procedural_gen       |
                     |  bots                 |
                     |  analytics            |
                     +-----------+-----------+
                                 |
                                 v
                   +---------------------------+
                   |     Event Log (JSONL)     |
                   |   + Run Metadata (JSON)   |
                   +-------------+-------------+
                                 |
          +----------------------+----------------------+
          |                                             |
          v                                             v
+---------------------------+               +------------------------+
|   Dev Debug Viewer        |               |   Desktop/Web UIs      |
|(Pygame,                   |               |------------------------|
|game engine viewer planned)|               | YAML Editors (SOP/Scen)|
|  reads JSONL events       |               | AAR / Replay Viewer    |
+---------------------------+               | Multi‑Run Analytics    |
                                            +-----------+------------+
                                                        |
                                                        v
                                           +---------------------------+
                                           |   Headless CLI Runner     |
                                           |  (single or batch runs)   |
                                           +-----------+---------------+
                                                       |
                                                       v
                                           +---------------------------+
                                           | Aggregated Metrics (DB)   |
                                           |     SQLite / CSV          |
                                           +---------------------------+
```
---

### Tech Stack and components
- **Simulation / AI / Tools** — Separate python modules for core simulation, bot / sop behavior evaluation, procedural building generation, bot primitives, analytics analysis, and shared schema
- **Debug viewer** — Pygame (temporary, to be replaced with Godot or Unity or similar for better UX)
- **Desktop UIs** — Browser (electron long term) app to let users create, view, and edit local (text + visual tree) yaml config files. FUnctions as SOP editor, scenario editor/manager, AAR/replay viewer (timeline + heatmap), analytics dashboard, local file manager.   Uses TypeScript (React + Vite depending on UI requirements); **Monaco** or **CodeMirror 6** for YAML editing; Package with **Electron** ( for long term).  
- **Batch & analytics** —Python CLI for headless runner, produces aggregated metrics and AAR artifacts.  ; **SQLite** for time series; JSONL + CSV for portable exports.  
- **CI / builds** — GitHub Actions; cross‑platform build targets (Windows/macOS/Linux)
---

### Data formats (examples)
- **Scenario / SOP** — YAML files for human editing and versioning.  
- **Event log (JSONL)** — append‑only; each line is a JSON event. Example:
```json
{"time": 12.4, "event": "hose_deployed", "actor": "Engine1", "pos": [4,7], "params": {"gpm":125}}
```
- **Run metadata (JSON)** — `{ "run_id": "...", "seed": 12345, "scenario": "rural_fast_burn.yaml", "sop": "aggressive_attack.yaml" }`  
- **AAR export** — JSON timeline / log, metrics, CSV for aggregated metrics.
---

### Project structure
_Potential structure based on current plan_
```
/firecmd-trainer
  /sim_core
    #  python modules for simulation
  /sop_engine
    #  python modules for firefighter and civilian behavior during simulation based on SOPs
  /procedural
    #  python modules to generate builings procedurally
  /cli
    #  python modules to run batch simulations for collecting large amounts of data
  /viewer_dev
    pygame_viewer.py
  /ui
    /web
      #  web based editors for creating and editing config files
    /desktop
      #  electron packaging for future deployment
  /analytics
      #  python modules to parse logs and create actionable data
      #  also DBs and dashboards
  /data
      #  user and preset configuration including SOPs, runs, buildings, anb scenarios
```
---