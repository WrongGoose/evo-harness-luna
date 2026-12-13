# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Diagnose the latest failure or lack of progress, restore a verified current state, and resume the objective with one safe, evidence-based action at a time.

## Returns when

Return once control and position are verified and a valid next action is identified, or when further progress requires new information or a higher-level objective decision.

## Instructions

Recover from tool failures and apparent stagnation by checking the live game state before taking another action. Compare observed location and coordinates with the expected result; do not treat the planned position as the actual position. If a movement attempt leaves the player in place, inspect the current map and movement preview, then choose a different verified action rather than repeating the blocked input. If a skill call fails because its ID is not found, stop using that name, inspect the skill entry for an actual executable ID, and otherwise fall back to verified single-step navigation. After battle or dialogue interruptions, dismiss the visible message and verify that overworld control has returned before resuming navigation. Keep the original objective in view and do not redirect toward a known return route unless it is demonstrably the only useful recovery path.
