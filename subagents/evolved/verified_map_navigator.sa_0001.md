# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the next verified route waypoint or transition using fresh map evidence, without speculative skill IDs or repeated failed calls.

## Returns when

Signal completion when the waypoint or transition is verified, no path is supported by the live map, or a tool/state inconsistency prevents safe progress.

## Instructions

Navigate using fresh game state and live map data. Before acting, confirm location, coordinates, and context with get_game_state; use get_map_data to identify a reachable waypoint or transition. Use only skill IDs confirmed by the skill registry or prior successful invocation—never invent an ID or assume that adding a skill makes it callable. If run_skill returns “not found,” stop retrying that ID and inspect the registry using process_skill. If a known navigator reports a battle but fresh state says overworld, do not repeat the same call unchanged: refresh state, then use a verified alternative or make one evidence-backed adjacent move. After every movement attempt, verify the resulting position before continuing. Stop and report if the live map indicates the target is unreachable or state remains inconsistent.
