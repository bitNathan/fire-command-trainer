# Fire Command Trainer Design Overview
_Non-technical explanation of application features and goals_

## Project goals and core value

- **Primary goal** — enable commanders to practice time‑critical decision making, resource placement, and SOP validation in varied rural/residential scenarios.  

- **Training value** — reproduce logistics constraints (tanker shuttles, hydrant gaps, mutual aid delays) and apparatus placement consequences so users learn the operational tradeoffs that affect survivability and property loss. 

---

## High‑level feature set

- **Procedural incident generation** — randomized or user‑specified residential scenarios with construction type, floor plan, occupancy, time of day, and hydrant availability.  
- **SOP authoring** — rule‑based editor for size‑up checks, attack sequence, search priorities, ventilation timing, and conditional branching.  
- **Automated crews (bots)** — execute SOPs with human‑like delays and variance; allow interruption and reassignment by the player.  
- **Rural logistics modeling** — explicit tanker shuttle, dump tank, relay pumping, and rural‑hitch mechanics that affect water‑on‑hose timing and sustained flow.   
- **Apparatus placement mechanics** — engine/truck/tanker positioning affects hose deployment time, ladder reach, and safety corridors.   
- **Continuous simulation** — fire growth, smoke/temperature, and occupant behavior evolve during response and react to player/bot actions.   
- **Command interface** — set strategy (offensive/transitional/defensive), allocate teams, order evacuations, and trigger mutual aid.   
- **Metrics & AAR** — time to water, primary search time, victim survivability, water used, structural damage, and a timeline of decisions with recommended improvements.  

---

## Gameplay functions and player roles

### Modes

- **IC Training (high level)** — player issues strategy and priorities; bots execute SOPs unless overridden.  
- **SOP Designer (planning)** — author, test, and iterate SOPs across randomized scenario batches.

### Session flow

1. **Scenario selection** — random or YAML import.  
2. **Pre‑incident setup** — choose initial response, staffing, and SOP to deploy.  
3. **Automated execution** — bots run SOP for initial period (configurable; default 5 minutes) while simulation runs.  
4. **Player intervention** — assume command, reassign crews, change strategy.  
5. **Outcome & debrief** — metrics and decision timeline (showing decisions and preceeding situation)

---

## Precise gameplay mechanics (lists of concrete features)

- **Procedural structure generator** — room count, stair placement, window locations, construction type, and fuel load.  
- **Fire growth abstraction** — ignition point + room geometry + ventilation. deterministic spread and smoke curves that respond to water and ventilation actions.   
- **Occupant model** — probabilistic self‑evacuation, immobility, and survivability windows tied to smoke/heat exposure.  
- **Water logistics mechanics** — tanker shuttle cycle time, dump tank setup time, relay pump placement, and on‑scene tank capacity.   
- **Apparatus placement effects** — placement influences hose lay length, ladder reach, and time penalties for repositioning.   
- **Bot behavior variance** — random reaction delay and task completion speed variance
- **Mutual aid timing** — configurable arrival delays and automatic aid triggers based on SOP resource depletion or command request.

---

## Metrics, scoring, and debrief design

- **Primary metrics** — *time to water on fire*, *time to primary search complete*, *victim survivability*, *fire growth curve*, *water consumed*, *structural damage*.  
- **After Action Report** — chronological decision log and time varying heatmaps of smoke/temperature to replay full incident and show key decision points
- **Save logs** — Allow user to save situation and response logs for replaying later and/or repeating responses

---

## Scenario examples for training modules

- **Rural fast‑burn** — no hydrant, 12‑minute shuttle; test onboard tank aggressive attack vs. defensive posture.   
- **Multi‑room heavy smoke** — multiple occupants; coordinate search and suppression to maximize survivability.   
- **Mutual‑aid delay** — neighboring departments 10–20 minutes away; practice resource conservation and early requests. 

---

## Use cases

- **Short drills** — 10–20 minutes simulated time for focused decision practice. using standard SOPs in random scenarios 
- **SOP validation runs** — batch runs of the same SOP across randomized permutations to identify brittle rules using analytics and long term trends.