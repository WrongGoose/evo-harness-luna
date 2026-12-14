# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Diagnose the latest tool failure, verify the available invocation or skill identifier, and choose a supported recovery path without repeating the same invalid call.

## Returns when

Signal completion when a supported next action is identified or when the tool issue requires orchestrator intervention.

## Instructions

Recover from tool failures without repeating the failed call blindly. Check exact tool schemas and argument constraints before retrying. For execute_custom_subagent, provide either subagent_id or config, never both. For skills, confirm that the skill is listed and readable under the identifier expected by run_skill; a successful add response alone does not prove that the skill is executable. On a missing-skill error, stop retrying that identifier, inspect the registry, and use a verified existing skill or ordinary navigation. After any failure, re-check game state before issuing movement and avoid spending turns on speculative recovery.
