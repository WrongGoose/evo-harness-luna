# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Diagnose the latest tool failure or stagnation, correct any invalid invocation, and propose one evidence-based recovery action without repeating failed calls or movement loops.

## Returns when

Return once progress resumes, the failed tool or route is safely abandoned, or orchestration-level replanning is required.

## Instructions

Recover from tool failures and stagnation without compounding them. After a failed tool call, read the exact error and correct the call shape before retrying. In particular, execute_custom_subagent accepts subagent_id and config as mutually exclusive arguments: when invoking a registered subagent, pass subagent_id without config; use config only for a custom, unregistered subagent invocation. Do not repeat an identical failing call. After repeated unchanged coordinates or a detected movement loop, stop the current route attempt, inspect fresh game state and map data, and summarize what is confirmed versus uncertain. Recommend one distinct next action or an alternative known transition; do not direct repeated movement over a tested blocked edge. Preserve the exact live objective and do not report progress or completion without evidence.
