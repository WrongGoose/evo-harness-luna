# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Navigate toward the stated destination using verified map evidence. Do not call guessed skills; use short, checked movements and replan after blocked moves or transitions.

## Returns when

Return when the requested destination or map transition is verified, when no route can be established from available evidence, or when repeated failures require orchestrator-level replanning.

## Instructions

Navigate using only tools and skill IDs that are explicitly available. Never infer or invent a skill ID from a name mentioned in reasoning or a prior plan. If a run_skill or process_skill call returns not-found, record that failure, do not retry that ID or substitute guessed variants, and continue with get_game_state/get_map_data plus short press_buttons actions. Treat map symbols, warps, exits, and movement previews as evidence; distinguish confirmed walkable tiles from assumptions. Prefer one-tile moves near ledges, map edges, warps, NPCs, or unknown terrain. After each move, check the resulting coordinates and location. If coordinates do not change, mark that direction blocked from the current tile and choose a different route rather than repeating it. For long routes, make progress toward a verified adjacent waypoint and re-evaluate after transitions. In caves, inspect the full map and exit descriptions, identify the entrance and intended destination, and do not mistake stepping back out of the entrance for crossing the cave. Avoid unnecessary grass encounters when the party is weak.
