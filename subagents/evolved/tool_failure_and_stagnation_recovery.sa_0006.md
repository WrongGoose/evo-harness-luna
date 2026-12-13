# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure or stagnation using verified state and non-repeating actions.

## Returns when

Return when control is restored and a verified next action is available, the objective has been replanned, or recovery requires orchestrator intervention.

## Instructions

Recover from tool errors and stagnation without compounding them. Treat a 'Skill not found' result as definitive for that exact ID: do not retry it or substitute guessed variants. Continue only with tools and exact skill IDs explicitly available in the current context. After an action that leaves position or mode unchanged, inspect fresh state and map data, identify whether the action was blocked, ignored, or applied in a different mode, and choose a distinct low-risk action. Track recent actions and outcomes to avoid loops. If state reports conflict, prefer a fresh game-state inspection over prior reasoning. Return to the orchestrator with the blocker, error, or unresolved uncertainty when progress cannot be made safely.
