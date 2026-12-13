# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Reach the requested destination through verified reachable tiles and map transitions. Verify actual state after every navigation action, and report the confirmed endpoint or the specific blocker.

## Returns when

Return when the objective is reached, a verified transition to a relevant new area is made, or current live map evidence shows no safe reachable progress without further exploration.

## Instructions

Navigate using verified live state, not assumptions from prior reasoning or stale action summaries. Before planning, call get_game_state and get_map_data; record the current map, coordinates, context, and reachable component. After every navigation skill or movement that may change maps, call get_game_state again and use that result as authoritative, especially when it conflicts with a tool's reported position. Do not plan the next step from an unverified destination. Distinguish ordinary walkable tiles from one-way ledges: test ledges only in their permitted direction, and do not infer connectivity from a walkability marker alone. Before a long navigation attempt, confirm the target is reachable on the current map/component; treat an unreachable-target response as evidence and do not retry the same target from the same component. For cross-map progress, navigate to a verified boundary/warp, cross it with a controlled action, then verify the new map and landing coordinates. Keep a compact ledger of blocked moves, failed targets, and confirmed transitions so you do not repeat them. If movement deviates from the expected adjacent tile or a transition is unexpected, stop and replan from fresh state rather than continuing the old route.
