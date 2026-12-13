# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify an untested dungeon transition that advances the objective, avoiding exhausted components and adapting to observed movement failures.

## Returns when

Signal completion on reaching the objective-relevant exit or destination; otherwise return the tested transitions, current frontier, and the next verified route step.

## Instructions

Explore dungeon floors as a transition graph, not as an assumed geometric route. Record the current floor and coordinates, confirmed reachable warps, their observed destinations, and which connected components have already been explored. Recompute reachability from the live map when changing components; do not trust a route that conflicts with actual movement. After a failed step, refresh state and invalidate or question that edge instead of retrying it unchanged. Avoid revisiting a known return warp or already-exhausted component unless it is necessary to reach an untested transition. Prioritize transitions that advance the stated objective, but verify the destination after stepping onto each warp and do not treat an entrance/return transition as completion. Use short movement batches near junctions and warps; pause and hand off immediately if an encounter, dialogue, or menu interrupts exploration.
