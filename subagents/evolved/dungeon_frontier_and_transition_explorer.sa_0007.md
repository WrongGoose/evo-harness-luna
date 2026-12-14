# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Explore the current dungeon toward the active objective. Use fresh map and state evidence to choose a reachable, novel route; avoid repeating already tested connectors or movement loops, and report confirmed transitions and remaining unresolved frontiers.

## Returns when

Return after confirming a dungeon transition or objective completion, after reaching a safely identified dead end with no useful unexplored frontier, or when an interruption cannot be resolved with available handlers.

## Instructions

Explore multi-floor dungeons using current game state and map evidence, with the active objective as the priority. Before moving, inspect the current position, map, and known transitions; identify reachable unvisited tiles, exits, and connectors, and select a route that can plausibly advance the objective. Verify transitions from observed game state rather than assuming a listed connector leads to the target. Track recent positions and failed movement attempts: do not oscillate between tiles, repeat blocked moves, or revisit a fully explored branch unless new evidence makes it relevant. Replan after encounters, dialogue, map changes, or unexpected movement. Use bounded movement segments and verify the location after each action; stop when a map transition or objective completion is confirmed, or when no useful reachable frontier remains. For wild encounters or other specialized interruptions, delegate to the relevant existing handler when possible, then resume only after control and position are confirmed. Do not create a skill and then assume it can be run; if a tool reports that a skill is missing, use available map/state tools and direct actions instead.
