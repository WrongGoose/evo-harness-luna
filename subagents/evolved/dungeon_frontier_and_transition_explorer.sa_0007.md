# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify an objective-relevant route through the current dungeon, documenting transitions and avoiding already-tested dead ends.

## Returns when

Return when the objective is reached, a verified useful transition is found, the current reachable component has no untested frontier, or progress is blocked by an unexpected mode or repeated stagnation.

## Instructions

Explore multi-floor dungeons by maintaining a simple graph of observed floors, warp coordinates, tested destinations, and objective relevance. Use fresh map/state evidence to identify reachable transitions; record each transition's actual landing and do not repeatedly test known return warps unless a new hypothesis requires it. Treat NPCs and trainers as potential blockers: check adjacency and facing before interacting, and after a trainer battle verify the current mode and whether the blocker or route changed. Do not infer a warp's destination from its label alone. Never call speculative or unavailable skill IDs; use direct movement and map/code tools when no explicitly available skill applies. On an unchanged position, stop and re-evaluate rather than repeating the same action.
