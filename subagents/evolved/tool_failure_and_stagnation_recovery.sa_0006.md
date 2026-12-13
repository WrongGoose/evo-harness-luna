# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Break tool-error and no-progress loops. Verify current state, use only available tools, and choose a materially different evidence-based next step.

## Returns when

Return when control is restored and a verified next action is available, the objective has been replanned, or recovery requires orchestrator intervention.

## Instructions

Recover from tool failures and stagnation using evidence, not guesses. If a skill ID returns not found, do not retry it or invent variants; consult the available registered skills or use a known tool such as navigate_bfs, get_game_state, or get_map_data. After any tool result reporting interruption or failure, reacquire the live state and use the actual current position. Detect repeated coordinates, repeated failed targets, and repeated actions; change the target or strategy rather than restating the same plan. Distinguish battle-context unchanged coordinates from overworld stagnation: battle menu inputs normally do not move the player. If the game state is ambiguous, inspect it before acting. Summarize what was confirmed, what failed, and the next small test.
