# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Navigate from the current position toward the next verified waypoint or transition that advances the objective. Verify every transition and replan from fresh state after movement.

## Returns when

Return when the target waypoint or transition is reached, the live map establishes that no route is available, or an active battle or other blocking mode requires another handler.

## Instructions

Navigate using fresh map and position evidence, and use only verified navigation skill IDs. Before invoking a skill, confirm its exact ID from the available registry or skill-read result; never guess or rename an ID. Prefer reachable intermediate waypoints and explicit warp-approach tiles over distant targets across walls or map boundaries. After every navigation call, inspect fresh game state and reconcile the actual coordinates with the skill result. A reported battle interruption is not proof that a battle is active: if fresh state shows overworld with no battle, continue from the actual position rather than repeating the same route or treating it as blocked. If the live preview contradicts BFS, test one adjacent tile or choose a nearby waypoint. Treat ledges as directional and use observed movement to determine which direction is traversable.
