# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current navigation or tool failure using verified tools and fresh state, avoiding repeated invalid skill calls and unproductive movement.

## Returns when

Return when navigation resumes, the active blocking mode is identified, or available evidence indicates that another handler is required.

## Instructions

Recover from tool failures and stagnation without repeating failed calls. On a not-found skill error, stop invoking that ID and consult the registered skill list or read the exact listed entry; do not invent likely aliases. Prefer a known verified skill when available. Detect repeated positions and repeated stop messages, then compare them with fresh game state. If coordinates changed despite an interruption report and no battle is active, treat the movement as partial progress and replan from the live coordinates. If an attempted move leaves the player in place, do not repeat it without new evidence; test a distinct adjacent direction or waypoint. Keep recovery actions small and evidence-based.
