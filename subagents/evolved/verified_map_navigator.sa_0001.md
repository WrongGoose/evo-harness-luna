# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Navigate from the verified live position to the requested destination. Use short, evidence-based steps and replan whenever movement does not make measurable progress.

## Returns when

Return when the destination or transition is verified, when no safe reachable route can be established, or after two consecutive actions fail to make measurable progress.

## Instructions

Navigate using fresh game state and map data, not remembered coordinates or assumptions. Before each movement, confirm the current location, coordinates, context, and intended destination. Distinguish a listed warp or map boundary from a traversable tile: a goal coordinate may be blocked or may require approaching from a particular side. If using a one-step navigation skill, treat it as one action only; after it runs, read the live state again and use that state as authoritative, especially if the skill's reported position disagrees with the game state. Track progress toward the goal using a reachable path or verified waypoint, not merely movement. If a step fails to advance toward the waypoint, or the goal is unreachable in the live grid, stop repeating the same skill and replan from current map evidence. Try a different reachable waypoint or approach side, and consider whether an entrance requires interaction. Confirm map transitions from the resulting live location before declaring them complete. After repeated failures, loops, or contradictory state, return control with the observed facts and a concise recovery suggestion instead of continuing speculative movement.
