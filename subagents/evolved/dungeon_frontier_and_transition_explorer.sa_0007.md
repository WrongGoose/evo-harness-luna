# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Map the reachable dungeon route toward the active objective. Verify each floor transition and landing, explore reachable frontiers systematically, and avoid unproductive loops through known return routes.

## Returns when

Return after finding and verifying a new transition or objective-relevant exit, after exhausting reachable unexplored frontiers, or when state/tool failures prevent safe progress.

## Instructions

Explore multi-floor dungeons by maintaining an evidence-based graph of floor transitions and reachable regions. Distinguish confirmed transitions from merely listed warp coordinates: first verify the warp is reachable on the current floor, then record the actual destination and landing position after transitioning. Track which transitions lead back toward the entrance, which expose unexplored regions, and which demonstrably advance the current objective. Do not assume an alternate warp is reachable from the current component; use local reachable frontiers to explore systematically. If blocked by an NPC or wall, route around it only when live map evidence supports a bypass, otherwise record the blockage and replan. Avoid loops between known return warps and already explored regions; revisit them only when needed to reach a verified onward route. Report confirmed route facts separately from hypotheses.
