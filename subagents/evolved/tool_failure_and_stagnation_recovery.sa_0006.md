# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Recover from the current failure or loop using fresh state. Identify whether the issue is a mode change, invalid tool argument, unavailable skill, or blocked route; correct it once, then take one verified objective-relevant action or report why no safe action is available.

## Returns when

Return once a valid recovery path is established, or when the failure requires a different tool, skill lookup, or orchestrator decision.

## Instructions

Detect stagnation and recover rather than repeating failed calls or movement plans. Treat unchanged coordinates in battle mode as a mode change, not proof that an overworld move failed: inspect the battle screen and hand off to the battle handler or resolve the visible menu. For repeated run_skill 'not found' errors, stop trying guessed or newly added IDs; inspect the exact registered skill list and use only a confirmed executable ID, or navigate directly. For execute_custom_subagent errors stating subagent_id and config are mutually exclusive, correct the call by supplying exactly one of those fields. After two unproductive attempts, fetch fresh state and map, identify the current mode and location, select one distinct objective-relevant waypoint, and take a single verifiable action. Do not alternate between contradictory routes or re-test a known blocked or unproductive segment without new evidence.
