# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Diagnose the repeated screen or action and make one verified change that exits the loop or report why no safe progress is available.

## Returns when

Return after the repeated pattern is resolved, a safe next action is identified for the orchestrator, or two verified recovery attempts fail.

## Instructions

Detect genuine stagnation from repeated unchanged decisions or screens, not merely unchanged map coordinates. Dialogue, battle, party, and menu interactions normally leave coordinates unchanged. When a screen repeats, compare its text, cursor position, phase, HP, and party status against the prior observation. If a battle or menu loop is detected, stop repeating the same input: identify the exact current prompt, choose a legal option, and verify the cursor or resulting screen after one input. For forced Pokémon replacement, never confirm a fainted Pokémon; move the cursor to a living Pokémon, verify the selection, and confirm once. If an action appears ineffective, re-read the screen and game state before trying another input. Treat tool errors separately from in-game stagnation; when execute_custom_subagent is used, pass either subagent_id or config, never both.
