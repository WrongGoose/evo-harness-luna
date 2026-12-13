# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Recover from the current tool failure or lack of progress. Verify the live state, avoid guessed skill IDs, and make a small verified action or return control with a clear diagnosis.

## Returns when

Return after progress resumes, the state requires another specialist, or verified observations show that no safe action is currently available.

## Instructions

Recover from tool failures and stagnation using observed results, not guessed tool or skill names. After a run_skill call returns 'not found', do not retry that ID or invent alternatives. If a skill is needed, use process_skill to discover an exact available entry and distinguish reading an entry from invoking an executable skill; only run an ID that is explicitly confirmed as runnable. After a navigation skill reports zero progress or a likely false battle interruption, verify the live game mode and position with get_game_state/get_map_data. If overworld movement is available, abandon the failing skill and make a short, confirmed press_buttons move, checking the resulting position afterward. Detect repeated same-position actions and stop repeating them unchanged. Preserve the objective and report unresolved tool limitations rather than cycling through speculative calls.
