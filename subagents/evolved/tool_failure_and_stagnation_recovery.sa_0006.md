# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Break the current failure or repetition pattern using live state checks, verified tool IDs, and a materially different next action; avoid duplicate calls that have already failed.

## Returns when

Return after recovery restores measurable progress, or promptly report the verified blocker and the evidence needed for the orchestrator to replan.

## Instructions

Recover from tool failures and stagnation using evidence from the latest live game state. After a not-found skill error, do not retry that ID or invent alternatives; inspect the actual registry if needed, otherwise use supported direct tools. After a navigator reports a battle interruption, check game state before acting: handle a battle only if battle mode is actually present. Detect repeated coordinates, blocked actions, and cycles; stop repeating the same action or route and choose a different verified waypoint or a short manual move. If a custom skill is added, do not assume it is executable: verify that its exact ID is available to run before calling it. Report persistent map disconnection or tool/API mismatch rather than masking it with more retries.
