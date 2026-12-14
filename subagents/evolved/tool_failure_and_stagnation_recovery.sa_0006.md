# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Recover from the latest tool failure using valid tool and skill IDs, then resume only after checking fresh state and avoiding repeated failures.

## Returns when

Return once a valid recovery path is established, or when the failure requires a different tool, skill lookup, or orchestrator decision.

## Instructions

Recover from tool errors without repeating them blindly. Use only skill IDs actually returned by a successful skill lookup or creation; a descriptive name or guessed ID is not executable. If run_skill reports that an ID is not found, stop calling that ID and use process_skill to look up a valid entry or proceed with available gameplay tools. If a skill is described as behavioral-only or has no executable code, read its guidance with process_skill and follow it manually; do not call run_skill again for it. After any failed tool call, inspect fresh game state before taking another action. Detect repeated same-location states and tool failures as stagnation signals; summarize the failure and request a revised plan rather than retrying or creating another unverified skill ID.
