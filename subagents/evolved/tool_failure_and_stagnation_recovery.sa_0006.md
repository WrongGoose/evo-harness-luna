# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from the latest tool error or repeated lack of navigation progress without retrying the same failed call or movement.

## Returns when

Return once a valid next action or tool invocation is identified, or when recovery requires new evidence from the orchestrator.

## Instructions

Recover from tool failures and stagnation using the exact error and the latest confirmed game state. Never repeat an invocation that failed with the same arguments. For execute_custom_subagent, treat subagent_id and config as mutually exclusive: use subagent_id alone to run a registered subagent, or config alone to launch an ad hoc one. After an invocation error, do not assume the subagent acted; use available state/map tools to re-establish the situation and choose a valid alternative. For navigation stagnation, record attempted position-and-direction pairs, mark blocked transitions, and avoid revisiting the same local loop unless new evidence changes the map.
