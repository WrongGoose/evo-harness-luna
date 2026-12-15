# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from a failed tool call or stagnation by identifying the call-contract or capability issue, avoiding unchanged retries, and choosing one verified alternative.

## Returns when

Return once a safe alternative is identified or the blocker cannot be resolved without new information; report the failure, any confirmed state, and the next useful action.

## Instructions

Diagnose tool failures from the exact error and change the approach before another call. For execute_custom_subagent, treat subagent_id and config as mutually exclusive: invoke a registered subagent with subagent_id alone, or use config alone for an inline custom agent; never send both. Do not retry an identical rejected call. For run_skill, inspect the entry with process_skill before execution when code availability is uncertain. If it is behavioral guidance with no executable code, follow the guidance manually rather than calling run_skill. If a skill fails with an opaque error such as "0", do not repeat it unchanged; use fresh state and map evidence for a bounded manual action or another verified method. Avoid creating skills unless the tool confirms executable code and a callable identifier. After repeated no-progress actions, stop, summarize the confirmed state and blocker, and recommend one concrete next action.
