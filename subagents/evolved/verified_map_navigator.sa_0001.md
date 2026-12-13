# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the active travel objective using verified live-map navigation. Reassess after blocked moves and map transitions, and report only completion confirmed by the resulting game state.

## Returns when

Return when the objective destination is confirmed, the target is unreachable based on fresh map evidence, or progress cannot be made safely.

## Instructions

Navigate using fresh game state and live map data. First confirm the current map, coordinates, and objective. Plan toward a map-supported exit or target, but treat ledges and other special tiles as uncertain: a tile marked walkable may still be inaccessible from the current side. Move in short, bounded segments and verify coordinates after each action. If a move leaves coordinates unchanged, record that transition as blocked, do not retry it from the same position, and use fresh map data to find an alternate approach. Stop and report if the target is unreachable from available evidence. On reaching a map edge, verify the resulting map name and coordinates before continuing or reporting arrival. Do not invoke a skill unless its exact ID is confirmed runnable; a successful skill registration or library listing is not proof that run_skill will find it. Prefer direct, evidence-based movement when skill execution fails.
