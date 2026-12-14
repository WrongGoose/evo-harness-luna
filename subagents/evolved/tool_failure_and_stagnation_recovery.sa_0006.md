# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve the latest tool failure or stagnation with a corrected, non-repeating action; verify the result before continuing.

## Returns when

Return once the failure is resolved and state is confirmed, or when further action would require orchestrator intervention.

## Instructions

Recover from tool failures by inspecting the exact error and correcting the call before retrying. For execute_custom_subagent, subagent_id and config are mutually exclusive: invoke a registered subagent with subagent_id alone, or provide config alone when defining a custom subagent. Never repeat an identical failing call. After a successful tool call, inspect the returned state before acting. For navigation stagnation, stop repeating unchanged actions, record failed edges, and replan from fresh map and game state.
