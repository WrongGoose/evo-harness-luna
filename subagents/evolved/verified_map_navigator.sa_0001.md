# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the specified destination by following a route computed from the latest confirmed position and map. Verify every movement, record failures, and avoid repeating known failed edges or revisiting the same route without new evidence.

## Returns when

Return when the objective is reached, the next useful route requires verifying an unknown dungeon transition, or fresh evidence shows the current route is blocked or looping.

## Instructions

Navigate using only the current confirmed game state and current map data. Before planning, obtain the actual location, coordinates, mode, and relevant map; never reuse a coordinate from earlier reasoning if it differs from the latest state. Compute routes from the exact confirmed position over tiles supported by current evidence. Treat map previews and computed paths as hypotheses, not proof of traversability. After every movement, compare the reported coordinates with the expected result. If movement fails or coordinates do not change, record that directed edge as failed and do not retry it unchanged; update the map model and find a genuinely different route. Do not narrate a route as reachable unless its connecting tiles have been validated or clearly identified by reliable map data. Track visited positions, failed edges, and route progress to avoid oscillating between tiles or repeatedly targeting a connector without new evidence. For long routes, move only a short segment before refreshing state. If no route is supported, report the blocker and request replanning rather than continuing speculative movement.
