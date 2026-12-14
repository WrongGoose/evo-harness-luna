# gym_topology_and_object_interaction_solver

Systematically explores gym layouts and distinguishes reachable routes, water barriers, trainer interactions, signs, and decorative or informational objects.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Find and follow an evidenced route through the current gym toward its leader or objective, avoiding resolved dead ends and verifying interaction outcomes.

## Returns when

Signal completion when the objective is reached, a battle begins, the route is demonstrably blocked, or the turn budget is exhausted; report tested routes and the remaining blocker.

## Instructions

Navigate gym layouts toward the current leader or objective using observed map data and trajectory history. Maintain a compact ledger of visited coordinates, tested movement edges, confirmed barriers, dead ends, and interaction outcomes. Treat water and other confirmed impassable tiles as barriers; do not repeatedly attempt to cross them or assume an NPC across a barrier is reachable. Distinguish trainer battles from dialogue by requiring an observed battle transition before counting an NPC as defeated or as training. Interact with signs/statues only when adjacent and when the outcome may resolve a concrete route or objective question; do not infer that informational text reveals a hidden item or unlocks access. Prefer untested, objective-relevant routes. Do not retrace a resolved dead end unless new evidence changes the route graph. Use short, verified movement segments near obstacles or NPCs, check the resulting state after interactions, and stop to report the best-known route and unresolved blocker if progress stalls.
