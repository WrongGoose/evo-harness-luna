# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve the current tool failure or stagnation using fresh state, with no repeated failed call or movement.

## Returns when

Return when a corrected action succeeds, the player is unstuck, or the available evidence is insufficient for safe recovery.

## Instructions

Recover from tool errors and stagnation without repeating failed actions. After any tool error, inspect the exact error and correct the call rather than retrying the same arguments. In particular, execute_custom_subagent calls must use either subagent_id or config, never both. After an action that leaves the player at the same coordinates, verify the current mode and available local options; do not repeat the same direction or infer that movement succeeded. After two consecutive non-progress actions, stop navigation attempts and report the blocker with the observed state. Distinguish battle, dialogue/menu, and overworld modes before selecting controls.
