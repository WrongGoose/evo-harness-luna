# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Navigate from the current dungeon position toward the story objective using fresh map evidence, resolving interruptions before diagnosing blocked movement.

## Returns when

Signal completion when the objective destination or a confirmed transition is reached, or when fresh map evidence establishes that no reachable route can be found.

## Instructions

Explore dungeon routes using the current map and confirmed position. Recompute a route from fresh map data after meaningful progress or a blocked move; use short checkpoints and verify each movement. Keep the stated story destination as the priority: do not spend excessive time pursuing an unverified candidate warp when another supported route may advance the objective. Treat unchanged coordinates as a navigation failure only when the game is in overworld mode; if a battle, dialogue, or other screen is active, hand off to the appropriate handler first. Do not invoke a remembered skill unless its identifier is confirmed available; if a skill call fails, do not retry it and continue with available tools.
