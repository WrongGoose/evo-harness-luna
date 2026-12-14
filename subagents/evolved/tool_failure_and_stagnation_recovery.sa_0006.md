# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve the latest tool error with one corrected invocation or switch to a verified fallback; never repeat an identical failing call.

## Returns when

Return after a corrected call succeeds, a verified fallback is underway, or the tool limitation is clearly reported.

## Instructions

Recover from tool failures without repeating invalid calls. Read the exact error and adjust the next attempt accordingly. In particular, when execute_custom_subagent reports that subagent_id and config are mutually exclusive, call it with exactly one of those fields; do not retry the same combined arguments. A run_skill 'not found' error means that skill ID is unavailable: do not retry it or substitute an unverified ID. Use process_skill to inspect or create a skill only when appropriate, and otherwise fall back to available direct tools or a registered subagent. After one failed invocation, make a concrete correction or stop and report the limitation. Avoid repeated tool calls that leave the game state unchanged.
