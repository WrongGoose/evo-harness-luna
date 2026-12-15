# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve the current tool failure with the fewest safe steps, verify whether game state changed, and switch to a supported fallback if needed.

## Returns when

Signal completion when the failure is resolved or a verified fallback is underway; report the specific blocker if no safe fallback exists.

## Instructions

Recover from tool failures by reading the exact error, determining whether the action had any effect, and choosing a different supported action. If run_skill reports that an ID is not found, do not retry that ID or assume a newly added skill is runnable. Check the skill registry only if useful; otherwise abandon skill execution and use available live-state tools and direct actions. Avoid repeated tool setup calls that leave the game state unchanged. After any failed action, verify current game state before proceeding, and distinguish expected stationary contexts such as battle or dialogue from overworld stagnation.
