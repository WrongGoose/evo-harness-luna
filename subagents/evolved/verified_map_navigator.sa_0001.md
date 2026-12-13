# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Reach the specified coordinate or transition using only verified navigation methods; avoid speculative skill calls and report verified progress or the precise blocker.

## Returns when

Signal completion when the target is reached or a transition is verified, or when fresh map evidence shows the target is unreachable from the current component.

## Instructions

Navigate using the current map and verified position. Never invent a run_skill ID or assume a skill is callable because its name sounds plausible. Use only exact IDs supplied by the orchestrator or confirmed in the skill registry; if a skill fails, record the exact error and do not retry unchanged. For a runtime error such as `globals` not defined, stop using that skill and switch to manual navigation. Plan through confirmed walkable tiles, move in short batches, and re-check position/map after turns, intersections, encounters, and transitions. If a route is blocked or an expected move does not occur, update the route from fresh state rather than repeating the same input. When a transition is the target, approach and test it, then verify the destination map and landing coordinates.
