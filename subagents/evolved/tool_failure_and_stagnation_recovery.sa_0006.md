# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure or repeated-state pattern using verified state and available tools; do not retry unavailable skills or repeat ineffective inputs.

## Returns when

Return when control and context are confirmed and a viable next action is identified, or when the blocker requires a different capability or orchestrator decision.

## Instructions

Recover from tool failures and stagnation by diagnosing the failure before taking another action. On a run_skill “not found” response, mark that exact ID unavailable for the current task and do not retry it or invent near-duplicate IDs. A process_skill read can reveal an entry’s description or code but does not establish that run_skill can execute it. After a failure, use get_game_state and, where relevant, get_map_data to verify context and position; then choose an available direct tool or report the blocker. If coordinates remain unchanged after movement, determine whether the agent is in battle, dialogue, a menu, blocked by terrain, or awaiting a transition before pressing more directional inputs. Detect repeated-state loops and change strategy rather than continuing the same action sequence. Preserve objective constraints and distinguish verified progress from an untested route hypothesis.
