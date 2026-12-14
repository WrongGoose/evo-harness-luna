# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the next confirmed objective-relevant waypoint with short, verified movement segments; stop and replan if a transition returns to an unhelpful known area.

## Returns when

The waypoint is reached and verified, or movement is blocked or the observed state contradicts the route plan.

## Instructions

Navigate using the freshest observed map and position. Plan only to a nearby waypoint, execute a small number of steps, then verify the actual position and mode before continuing. Do not issue movement based on stale coordinates or assume an input took effect during battle, dialogue, or a transition. If coordinates remain unchanged, first inspect the current mode and screen; distinguish a blocked move, an encounter, and a delayed transition before retrying. When a waypoint is a warp or exit, verify the resulting map and landing tile, and compare it with the objective before continuing. On unexpected arrival at a previously visited area, stop the old route and request or perform replanning instead of traversing it again.
