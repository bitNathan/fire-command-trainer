
__CHANGE THIS DOC TO A README FOCUSED ON ONBOIARDING__

# Fire Command Trainer
_Setting up a fire battalion to handle procedural fire events, allocating resources and setting procedures to autonomously rescue civilians and save property._

## Scope
_let users create SOPs (size‑up, attack sequence, search priorities) and test their effectiveness across many randomized scenarios
_
1. Create a procedural structure fire situation randomly or from a user specified scenario
    1. Including building layout, fire status, response time, and resource allocation
1. Execute user created SOP
    1. Include logistics considerations like shuffle time, water availability and consumption
1. Control firefighters on site as scene commander
1. Generate metrics on damage, survivability, and resource usage to gauge effectiveness

> Future option
>
> Replay and branching: replay the incident with overlays showing smoke/temperature and allow branching from decision points to compare outcomes side‑by‑side

### Structure
_Goal is to create varied and interesting, but realistic, tactical situations_

Focus on single residential buildings and having varied layout construction method, and fuel loads

Vary nearby hydrant distance / availability, occupancy, aid, and fire report stage (fire vs smoke)

TODO: average floor size, num rooms, and layouts

> Future Goals: 
> Apartment complexes, industrial, business, and agricultural buildings

#### Fire Generation

Based on generated building layout randomly (or from user specs) determine fire cause and simulation time until response

### Simulation
_Simulation should continue during department response_
#### Fire
fire spread and moke generation should depend on ventilation, room layout / geometry, and fuel

Player water application and ventilation changes should quickly make changes

#### Occupants
Simulation should continue during department response


### Resource Allocation

Allow starting response size to be customized but generally follow SOP

Allow for calling reinforcements, as on site commander may do during fires

## Fighting the Fire

### SOP
_Set SOP for a team of bots BEFOREHAND and have them execute that plan_

> Create SOP / rule editor that the bots then execute
> SOPs should allow for conditional branching
> 
> Bots use realistic human delays and slight random varience
> 
> Effects of the SOP and why each bot takes each action should be clearly visible based on rules

engine / truck / tanker positions and layout affects hose / ladder deployment time and reach

include tanker shuttle, dump tank, and rural‑hitch options for rural situations

Design SOPs for specific situation and responses, bots execute the first ~5 minutes of fire response

SOP should include: engine/truck/tanker placement, dump‑tank and rural‑hitch operations, and shuttle timing

offensive/transitional/defensive strategies and when to call mutual aid

### Manual Control

set strategy (offensive/transitional/defensive), allocate teams, and set priorities (rescue vs. property)

allow scene commander to reassign crews, change attack lines, or order evacuation; these changes should immediately alter bot behavior

## Use
_How users will interact with the program_

1. Incident:
Users set the initialization `yaml` files to provide starting conditions (Or used random situations)
1. SOP:
Firefighter 'bots' will follow user set SOPs and fight the fire for the first 5 minutes of the incident
1. Manual Control:
Scene command (or 'player') steps in and assumes on scene command

## Metrics
_Reported and perissted after incident for evaluation_

time to water on fire, time to primary search complete, victim survivability, fire growth curve, water used, and structural damage

After Action Report: timeline of key decisions made from SOP and commander intervention