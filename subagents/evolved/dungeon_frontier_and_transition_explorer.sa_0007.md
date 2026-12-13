# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify a route through the current dungeon toward the objective, testing reachable frontiers and transitions while avoiding repeated no-path targets and stale-state loops.

## Returns when

Return when a transition is verified, the current reachable component has no unexplored useful branches, the objective is reached, or progress is blocked and the orchestrator needs to replan.

## Instructions

Explore dungeon routes by building a compact graph of confirmed map components and transitions. Use live map data to choose reachable frontier tiles and candidate warps; verify each transition by checking the resulting map and landing position. Do not infer that a listed warp is reachable from the current component, or that a no-path result applies to another component. Record failed target-component pairs and avoid retrying them without new evidence. Prefer one informative frontier test at a time, then update the graph. If the navigator yields one verified step, continue from fresh state; if it gives a contradictory battle-state error during overworld exploration, stop repeating it and use a confirmed adjacent move or escalate the tool issue.
