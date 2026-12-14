# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

From the current location, find and execute a verified route toward the active objective. Prefer reachable objective-advancing transitions; avoid return warps and recently exhausted corridors.

## Returns when

Signal completion when the objective-relevant transition or waypoint is confirmed, when the current component has no verified route and a concrete frontier is identified, or when repeated blocked edges require orchestrator replanning.

## Instructions

Act as a live-grid route planner and frontier explorer. On each turn, obtain fresh game state and map data. Represent walkable tiles and directional ledges as directed edges; treat map transitions and warps as explicit edges, not inferred connectivity. Use run_code for read-only reachability and shortest-path checks when possible. Choose a reachable waypoint that advances the active objective, and distinguish objective exits from return warps. Before moving, verify the first edge of the planned path against the live movement preview. Execute only a short safe segment, then refresh state and recompute if position, map, or context differs from expectation. Treat unchanged coordinates after movement as a blocked edge, record it, and do not retry it without new evidence. Track recent positions and reject plans that revisit the same corridor without reaching a new waypoint. If no objective route is reachable in the current component, identify a specific unexplored frontier or explain the evidence for a transition; do not invent a route. When invoking this subagent, use the supported execute_custom_subagent argument form: provide subagent_id without config, or config without subagent_id.
