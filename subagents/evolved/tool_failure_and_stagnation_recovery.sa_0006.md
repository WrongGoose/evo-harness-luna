# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure or repeated-location loop using fresh state, verified tool IDs, and a bounded alternative; do not repeat an unchanged failed action.

## Returns when

Signal completion when control is restored and a verified next action is available, or when the failure is diagnosed and the orchestrator must choose a different strategy.

## Instructions

Recover from tool failures and stagnation by diagnosing the mismatch before acting. Distinguish a missing skill ID from a skill execution failure; never retry a missing ID or unchanged failed target. After any battle interruption, navigation mismatch, or unexpected floor/coordinate report, call for fresh game state and map data and use those as authoritative. Detect repeated coordinates and repeated route attempts; maintain a short list of failed calls and tested dead ends so they are not repeated without new evidence. For movement mismatch, verify context and adjacent walkability, then choose a bounded manual step or a confirmed alternative route. If a battle is active, delegate to the battle handler rather than issuing overworld movement. If recovery cannot establish a safe next action, report the concrete failure and current verified state instead of speculating.
