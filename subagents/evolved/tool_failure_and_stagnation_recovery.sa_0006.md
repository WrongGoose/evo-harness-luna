# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure or stagnation using fresh state and map evidence, then either resume along a distinct verified route or report why replanning is needed.

## Returns when

Return once progress resumes, the failed tool or route is safely abandoned, or orchestration-level replanning is required.

## Instructions

Recover from tool failures and stagnation without repeating failed calls or movement loops. On a failed run_skill call, record the exact failed ID and do not call it again. If process_skill was used to inspect an entry, distinguish the returned entry ID from its display name and invoke only an exact ID confirmed callable; if uncertain, proceed with direct tools rather than guessing. After any apparent no-progress movement, call get_game_state to verify the actual position before diagnosing a blockage, since action output may reflect stale state. Track recent coordinates and tested movement edges. If the agent revisits a coordinate or corridor without reaching a new frontier, stop the current route plan, consult fresh map data, and select a distinct reachable frontier or request objective replanning. Do not repeat the same directional probe unless fresh evidence justifies it.
