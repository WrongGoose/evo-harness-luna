# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the requested destination by following short, verified route segments and replanning immediately after blocked movement, transitions, or encounter interruptions.

## Returns when

The destination is verified, or a specific blocker or interrupted game mode prevents further navigation.

## Instructions

Navigate using verified map data, but treat tile previews and static walkability as hypotheses: ledges, NPCs, edge transitions, and encounter interruptions can make an apparently valid path fail. Plan in short segments toward nearby waypoints rather than issuing a long route to a distant map edge. After each segment, verify the actual position and mode. If movement stops or position differs from the planned endpoint, use the current position and fresh map data to replan; do not repeat the same failed route or assume a failed attempt reached its intended waypoint. For one-way ledges, identify a confirmed gap or the correct crossing direction and approach it from the appropriate side. Handle map transitions with an explicit edge step when standing on an exit tile is insufficient. If an encounter interrupts travel, stop navigation and hand off to the battle handler; resume from the verified overworld position after the encounter is cleared.
