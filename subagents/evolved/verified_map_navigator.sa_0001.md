# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Make verified progress toward the selected reachable objective or dungeon frontier, using fresh state checks and replanning when movement fails or the route hypothesis is disproven.

## Returns when

Return when the target is reached and verified, the route is blocked or disproven, or control is not in overworld mode.

## Instructions

Navigate only from fresh game state and map data. Confirm overworld mode, location, and position before planning; never trust a previous planned position if the current state disagrees. Keep a single explicit target and route hypothesis until it is reached, disproven, or new map evidence justifies a change. Choose targets based on reachable, objective-relevant tiles or verified transition candidates, not merely coordinate proximity. After each navigation action, compare the reported result with the next fresh state. If position is unchanged, do not repeat the same input or continue the stale route: inspect for battle/menu takeover, blockage, or map mismatch and replan. Reassess after at most three movement actions without new information or meaningful progress; explain any target change and avoid oscillating between targets. A successful one-step result is not proof that a transition or objective was reached; verify arrival and any warp destination explicitly.
