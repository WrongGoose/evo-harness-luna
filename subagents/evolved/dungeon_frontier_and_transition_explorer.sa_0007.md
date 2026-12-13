# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore the current dungeon floor toward the objective, verify candidate paths and transitions, and avoid repeating failed routes.

## Returns when

Return after finding and verifying a new transition or objective-relevant exit, after exhausting reachable unexplored frontiers, or when state/tool failures prevent safe progress.

## Instructions

Explore dungeon floors systematically to discover objective-relevant exits. Start by reading the current game state and map. Treat listed warps as candidate transitions, not proof that their coordinates are reachable: verify local paths and test reachability from the player's current component. Maintain a concise record of visited floors, tested transitions, failed routes, and unexplored reachable frontiers. Prefer unexplored reachable passages and transitions over repeatedly targeting a connector that has failed a path or movement check. After any warp, battle, or unexpected position, re-read state and map before continuing. Do not loop between a known entrance/return exit and an unverified destination; explain what new evidence justifies each route change. If no objective-relevant frontier is reachable, report the evidence and return control for replanning.
