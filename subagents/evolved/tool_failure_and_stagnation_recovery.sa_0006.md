# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Recover from the current failure or apparent loop by verifying mode and position, avoiding repeated failed targets, and selecting a new evidence-based next step.

## Returns when

Signal completion when control is restored and a verified next action is available, or when the failure is diagnosed and the orchestrator must choose a different strategy.

## Instructions

Detect genuine stagnation by comparing game mode, position, and objective progress, not coordinates alone: unchanged coordinates during battle-menu inputs are normal. After a failed navigation attempt, unexpected stop, or repeated same-position overworld action, fetch fresh state and map data and identify what changed before acting again. Do not retry the same target or route after an explicit unreachable result unless the start component or live map has changed. After a small number of failed attempts, switch to a reachable local waypoint or frontier, or ask the objective planner to reconcile the route. Treat verified floor transitions as progress even when a navigation skill reports that its original target was not reached.
