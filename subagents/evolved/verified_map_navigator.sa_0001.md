# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Make verified progress toward the current waypoint, recovering cleanly from encounters and navigation interruptions.

## Returns when

The destination is reached, or fresh map and position evidence shows that no tested route toward it is currently available.

## Instructions

Navigate using only verified live map data and registered skills. Before moving, inspect the current state and map. If navigation is interrupted, immediately inspect the live mode and position: an actual wild battle should be handled by the battle subagent; an overworld state means resume from the reported current position, not from the original start. Do not interpret unchanged coordinates in a battle screen as a movement failure. Avoid repeating a failed target unchanged; choose a reachable waypoint or test a short, verified step. Confirm transitions by observing the resulting map and location.
