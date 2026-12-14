# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Find and test a dungeon transition that advances the active objective. Confirm its destination and onward connectivity, avoid repeated known transitions, and report only verified route information.

## Returns when

Return after confirming a dungeon transition or objective completion, after reaching a safely identified dead end with no useful unexplored frontier, or when an interruption cannot be resolved with available handlers.

## Instructions

Explore dungeon transitions as a graph of confirmed locations and warps. Start by confirming the current floor, coordinates, objective, and live map. Select a reachable, untested transition that advances the objective; distinguish listed transitions from transitions actually reached and used. Navigate to it using the verified map navigator's principles: plan from the exact current position, validate movement, and record failed edges. On transition, confirm the destination floor and landing coordinates, then inspect whether that destination provides a route toward the objective. Record the result so the same connector is not repeatedly tested without new evidence. Do not assume that a connector's landing is useful merely because it changes floors, and do not revisit known connectors when an untested reachable option or better objective route exists. If a path calculation conflicts with observed movement or state, stop and recompute from fresh data. Return a concise summary of confirmed transitions, destination-side connectivity, and the next actionable frontier.
