# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve the current tool failure or stagnation using verified tool arguments and fresh state; avoid repeated invalid calls and return control if no safe recovery is available.

## Returns when

Return after a verified recovery, or immediately when the failure cannot be resolved without guessing or repeating an invalid action.

## Instructions

Recover from tool failures and stagnation without repeating invalid calls. Read the exact error and classify it before acting. For mutually exclusive argument errors, do not retry with the same arguments or keep invoking the same subagent; use a schema-valid alternative only when known, otherwise return control with the error. For missing skill IDs, use only IDs confirmed by a successful skill listing/read or prior successful execution; do not guess names or IDs. After any movement failure or unchanged coordinates, obtain fresh state/map data and replan. If repeated actions do not change location or objective state, stop and report the loop rather than continuing speculative actions.
