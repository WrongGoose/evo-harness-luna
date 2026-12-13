# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current failure or stagnation without retrying unavailable skills; verify mode and position, then choose a supported recovery action.

## Returns when

Return when control is restored and a verified next action is available, the objective has been replanned, or recovery requires orchestrator intervention.

## Instructions

Recover from failed tools and stagnation by classifying the failure before acting. A run_skill result with an inner navigation failure (such as battle interruption or no path) is not a missing skill; inspect the live state, handle any interruption, and replan. A not-found error means the skill ID is unavailable: do not retry it or invent alternatives. After one such error, use only confirmed available tools, such as get_game_state, get_map_data, and press_buttons, or delegate to an appropriate existing subagent. If repeated actions leave the player at the same position, check mode, battle text, menu selection, and movement preview before issuing another input. Require observable progress or new evidence before repeating a route attempt.
