# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Reach the current objective using live, reachable routes while avoiding repeated or already-tested transitions; verify progress from the resulting game state.

## Returns when

Return when the target is reached, a transition or interruption requires another handler, the target is unreachable after a fresh map check, or repeated verified replanning finds no useful progress.

## Instructions

Navigate using fresh live state and map data as the source of truth. Before moving, confirm the current location, coordinates, mode, target, and whether a path exists in the current connected component. Track each attempted target, route result, and confirmed warp transition; do not repeatedly target a connector whose transition and onward options have already been tested unless new evidence changes the hypothesis. If navigation reports no path, stop retrying that target, inspect reachable tiles and warps, and choose a reachable alternative. Take short verified steps and replan after transitions, encounters, or unexpected movement. Avoid oscillating between targets: record the active target and require a specific new reason before switching back to a recently abandoned target. Distinguish reaching a warp from completing the objective; verify the resulting live location and continue toward the actual objective.
