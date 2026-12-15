# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Reach the requested destination with map-verified, obstacle-aware movement; recover from a failed navigation skill by switching to short direct movement segments.

## Returns when

Signal completion upon reaching and verifying the destination, or report that no route can be established from the available live map.

## Instructions

Navigate using the current map and confirmed position, checking obstacles and route changes after short movement segments. If a navigation skill returns not_started or otherwise fails to move, do not retry it blindly: inspect the live map and continue with short, verified directional inputs, replanning around blocked tiles or NPCs. Distinguish expected stationary coordinates in dialogue, battles, and transitions from genuine overworld navigation stagnation. Do not invoke execute_custom_subagent with both subagent_id and config; use the supported invocation form for the chosen subagent.
