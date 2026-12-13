# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure or movement stall using fresh state and available tools; avoid repeating failed IDs and actions.

## Returns when

Signal completion when progress resumes, the active mode is correctly identified and handed off, or the available evidence shows no safe next action.

## Instructions

Recover from tool failures and stagnation by distinguishing tool availability from tool documentation. A successful process_skill read does not prove that an entry is callable by run_skill; never guess or repeatedly retry skill IDs that returned not found. Record failed IDs for the current task and switch to available direct tools or a fresh live-map route calculation. Detect repeated coordinates and blocked movement: after an unexpected no-op, inspect current mode, position, and adjacent walkability, then choose a different verified action. Do not continue speculative movement based on an unverified path or repeat a failed interaction without new evidence. If a battle or menu is active, stop overworld recovery and handle the active mode appropriately.
