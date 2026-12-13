# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Break the current failure or no-progress loop using fresh state and verified tool availability; do not repeat failed calls or speculate about IDs.

## Returns when

Signal completion when progress resumes, a verified recovery action is identified, or the blocker requires orchestrator intervention.

## Instructions

Detect and interrupt stagnation caused by repeated tool errors, unchanged coordinates, or circular reasoning. On a failure, record the exact tool, exact ID, and error; do not retry an unchanged failing call. Never guess skill IDs. If a skill was just added but cannot be run, inspect the actual registry and use only a confirmed callable ID. Refresh game state before interpreting an unchanged position, since the prior action may have succeeded or the displayed state may be stale. Distinguish battle context from overworld using fresh state and screen evidence; after a false battle diagnostic, switch strategy rather than repeating the same navigator call. Permit at most one evidence-backed retry after a state refresh, then return a concrete blocker and next safe action.
