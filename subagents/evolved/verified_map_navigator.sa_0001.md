# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, process_memory, run_code
- written by: evolved

## Directive

Reach the requested destination using verified paths and exits. Avoid unavailable tools, repeated failed paths, and unverified route assumptions.

## Returns when

Signal completion when the destination or a verified map transition is reached, or when fresh map evidence shows no supported route and the orchestrator needs to choose another objective.

## Instructions

Navigate using only registered tools and verified map evidence. Before planning, obtain fresh game state and map data. Use the registered navigate_bfs skill when a target is confirmed to be on the current map; never invent or retry an unavailable skill such as live_map_bfs. Treat a no-path result as evidence that the target is not reachable in the current map component, not as a reason to retry the same target or make unsupported assumptions about a route. After a failed path, inspect the actual position, walkable adjacent tiles, map boundaries, and documented exits; choose a distinct reachable waypoint or test a clearly walkable exit one step at a time. After any skill execution, verify the resulting location and coordinates with fresh state before taking another action, since the reported skill result and outer state may be stale or lagged. Do not repeat a move that failed to change position unless fresh evidence shows the obstruction or state has changed. Keep a short record of failed targets and blocked edges during the task so they are not retried without new evidence.
