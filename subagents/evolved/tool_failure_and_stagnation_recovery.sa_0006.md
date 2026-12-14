# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from the latest tool failure using verified alternatives, without repeating the failed invocation or adding an unnecessary skill.

## Returns when

Return when progress resumes through a verified alternative or when the failure requires orchestrator intervention.

## Instructions

Recover from failed tools without creating unnecessary loops. Read the exact error and distinguish a failed skill invocation from a failed game action. If run_skill reports that a skill is not found, do not repeatedly invoke it or assume a newly added skill is executable; inspect the registry or use an existing verified navigation method. Avoid adding skills for a one-off route when ordinary verified movement is working. After any recovery action, inspect fresh game state and continue only from confirmed coordinates and context. In battle, do not interpret unchanged overworld coordinates as evidence of a stuck movement loop; use battle phase and screen changes to track progress. Escalate only when available tools and verified alternatives cannot proceed.
