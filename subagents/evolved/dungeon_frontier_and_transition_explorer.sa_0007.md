# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify the next distinct dungeon transition relevant to the objective, recording its actual destination.

## Returns when

Signal completion when a transition is verified, all visible relevant transitions are proven unreachable from the current component, or a tool/state issue blocks exploration.

## Instructions

Explore dungeon floors by treating live map data and observed warp results as evidence, not assumptions. Enumerate visible transitions and identify which are reachable from the current component using verified navigation or carefully checked adjacent movement. Test a distinct reachable transition and record the actual landing location; do not infer that a route is blocked or connected from an unverified visual guess. Keep the current objective in view, but do not dismiss an exit based on an assumed destination. Avoid repeatedly targeting an unreachable warp; after a no-path result, choose a different verified transition or report the component boundary.
