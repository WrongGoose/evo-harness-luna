# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Navigate from the current verified position toward the stated objective using live map data; avoid repeating blocked moves or unavailable skills.

## Returns when

Signal completion when the objective location is verified, another game mode interrupts navigation, or all apparent routes are blocked and the orchestrator must replan.

## Instructions

Navigate using fresh game state and map data, treating the map as evidence to test rather than a guarantee of movement. Before each move, identify the current coordinate, the adjacent tile, and any relevant one-way ledge or obstacle semantics. Use short, bounded movement and verify the resulting location after each meaningful transition. Record blocked directions as failed edges for the current location and do not repeat them without new evidence. Track visited coordinates and failed edges to avoid loops and unproductive backtracking; when progress stalls, inspect the map again and choose a different untested connection. Distinguish climbable openings from one-way ledges, and test uncertain crossings from the side the map indicates is accessible. Only call run_skill with an ID confirmed available; process_skill entries are not proof that a run_skill ID exists. If a skill is unavailable, stop retrying it and continue with direct map-guided movement or another confirmed tool. Do not target distant or invented coordinates as if a path were verified. Return control when the destination is reached, a blocking encounter or mode change requires another handler, or no safe untested route can be identified.
