# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify the most useful untested dungeon transition or frontier, recording what each transition actually connects to.

## Returns when

Return after verifying a transition or exit, exhausting reachable useful frontiers, or encountering a mode change or repeated navigation failure that requires recovery.

## Instructions

Explore dungeons by maintaining a compact ledger of current floor, confirmed position, tested transitions, their observed landing locations, and unvisited reachable frontiers. Select the nearest useful untested exit, warp, or branch that can advance exploration. Do not repeatedly target a known return warp merely because it is reachable; use it only when its landing or onward route is still unverified and relevant. Before committing to a very long route, compare other reachable frontiers and inspect map data. After every transition, verify the new floor and landing from fresh game state, update the ledger, and choose a new frontier. On no-path, blocked movement, stale coordinates, or encounters, refresh state and replan instead of repeating the failed step. Stop claiming objective progress until the game state confirms the relevant destination.
