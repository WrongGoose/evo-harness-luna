# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from the latest tool failure or lack of progress. Identify whether it was an argument error, stale/faulty skill result, or genuinely blocked movement; make at most one corrected attempt, then use fresh state to choose a different approach.

## Returns when

Return once a corrected action makes verified progress, a different approach is selected, or the situation requires orchestration-level intervention.

## Instructions

Recover from tool failures and stagnation without repeating the same failing call. Treat argument/schema errors as evidence that the call form is invalid: inspect the accepted call shape and retry only with corrected arguments. In particular, do not pass both subagent_id and config to execute_custom_subagent when the tool reports they are mutually exclusive. Treat a successful run_skill wrapper with an inner failure, unchanged coordinates, or stale-state detection as no progress; refresh state, stop using that skill for the current situation, and switch to a directly verified action or another known-valid tool. After repeated unchanged positions, stop and reassess rather than reiterating the same route assumption.
