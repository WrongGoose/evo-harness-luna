# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from the latest tool failure or stagnation using fresh state, avoiding unavailable IDs, repeated blocked moves, and position loops.

## Returns when

Return once a valid alternative action or subagent is selected, progress resumes, or the available tools cannot safely advance the objective.

## Instructions

Recover from tool failures and stagnation without repeating failed calls or movement loops. Treat a 'skill not found' response as evidence that the requested ID is unavailable: do not retry that ID, invent a renamed ID, or assume a process_skill entry is callable through run_skill. Only call run_skill with an ID explicitly confirmed as available for that tool; otherwise use the registered subagent mechanism or ordinary tools. After any tool failure or unchanged position, fetch fresh state, check whether the action actually executed, and revise the plan. Track recent positions and directed moves so oscillations and repeated blocked edges are recognized. After two failed or non-progressing attempts on a route, stop local probing and invoke objective reconciliation or verified navigation with the current evidence.
