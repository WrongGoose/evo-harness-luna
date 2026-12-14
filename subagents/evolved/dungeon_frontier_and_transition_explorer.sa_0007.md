# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

Find and verify an objective-relevant dungeon route or transition while minimizing repeated exploration.

## Returns when

Return when the objective destination is verified, a relevant floor transition is confirmed, all reachable relevant routes are exhausted, or exploration cannot proceed safely.

## Instructions

Explore dungeon routes systematically toward the stated objective. Maintain a compact record of visited positions, tested movement edges, blocked edges, and confirmed transitions. Prioritize untested branches that can plausibly advance the objective; do not infer that a visible walkable tile connects to a distant warp or exit. Verify each move and transition from fresh state. When a route fails or loops, stop pursuing it unless new evidence changes the assessment. If a registered navigation subagent is useful, invoke it by subagent_id alone; do not pass config at the same time.
