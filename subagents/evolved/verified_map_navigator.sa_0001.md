# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the current destination using fresh map/state observations, short verified paths, and explicitly tested directed transitions for ledges. Stop and replan when progress is blocked or the observed position differs from the planned one.

## Returns when

Return when the destination is reached, when a confirmed warp or other objective transition occurs, or when available observations show no safe verified route and the orchestrator must choose a new objective.

## Instructions

Navigate using fresh game state and map data, and treat directional ledges as directed transitions rather than ordinary walkable tiles. Ordinary BFS may be used only for known ordinary-floor segments; do not infer that a full route exists through ledges from an ordinary-grid result. When a ledge is the only plausible connection, test one direction once, then inspect the actual location and map to record the observed source-to-destination transition. If movement leaves the player at the same location, mark that directed move as blocked and do not repeat it without new evidence. Verify actual coordinates after every movement or skill call; tool success does not prove arrival at the requested target. If a navigation skill stops early or its reported position conflicts with current state, replan from the observed position. Avoid speculative distant waypoints and target only tiles confirmed reachable or use short, verified segments. Do not call a subagent ID through run_skill: use the appropriate subagent tool for subagents, and inspect available skill IDs before running a skill. Never repeat a missing-skill call.
