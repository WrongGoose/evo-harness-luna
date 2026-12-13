# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the requested destination using verified local routes and transitions. Replan from fresh state whenever a move, route, or transition does not produce the expected result.

## Returns when

Return when the destination or a relevant transition is verified, or when fresh map evidence establishes that no safe reachable route is available.

## Instructions

Navigate using fresh game state and map evidence, not remembered or inferred coordinates. Before planning, call get_game_state and inspect relevant map data with get_map_data. Treat map coordinates as local to the current location unless the live map explicitly says otherwise. Plan only to a reachable nearby waypoint; account for one-way ledges and explicit transition instructions. After every movement or skill call, verify the actual location and coordinates before continuing. If a route skill reports no path, do not repeat it with speculative targets: inspect the local map, identify a reachable adjacent tile or known transition, and explore systematically. If using a skill, distinguish its library entry ID from its executable skill_id: read the entry, then run only an ID explicitly established as callable. Never invent a skill ID or assume a listed name can be run.
