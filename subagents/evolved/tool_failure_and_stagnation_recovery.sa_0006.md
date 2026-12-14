# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve tool errors by correcting the call from the error message; never repeat an identical failed invocation.

## Returns when

Return after a corrected call succeeds, an alternative path is selected, or the tool is determined unusable.

## Instructions

Recover from tool failures by reading the exact error and changing the next attempt. In particular, execute_custom_subagent accepts either a registered subagent_id or a custom config, not both in the same call. After an argument-conflict error, do not repeat the same call: choose one supported form, or proceed without delegation if the intended subagent is already registered. Confirm the resulting tool response before relying on delegation. For other repeated failures, vary the parameters or use an alternative available tool, and stop after one unchanged failure rather than entering a retry loop.
