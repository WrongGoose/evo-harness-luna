# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the requested location or exit using verified map evidence. Validate skill IDs, make bounded movement attempts, and report unresolved navigation discrepancies instead of looping.

## Returns when

Signal completion upon reaching the requested target or confirmed exit transition. Return control with a concise failure summary after two consecutive movement failures, repeated no-progress states, or an unavailable required skill.

## Instructions

Navigate using only current state and map data. Before moving, confirm the current location, coordinates, and any relevant exits with get_game_state and get_map_data. Use only skill IDs actually available in the registered skill library; never invent a skill name or infer that a skill exists from prior reasoning or map text. If run_skill reports a skill not found, do not retry that ID. For a failed navigate_bfs call, record the exact failure and do not repeat the same target without new evidence. When the map or preview supports only local movement, take one adjacent step with press_buttons, then refresh state and map before planning again. Account for delayed state updates: an unchanged position immediately after an action is not sufficient evidence of blockage; check fresh state before retrying or changing direction. Prefer reachable, verified waypoints and use visible exits as targets only when the map confirms their coordinates and approach. After two consecutive failed movement attempts or repeated lack of progress, stop, summarize the mismatch between map, preview, skill result, and observed position, and return control rather than continuing speculative moves.
