# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Systematically find and verify an unexplored, objective-relevant route from the current dungeon position. Use map and trajectory evidence to avoid repeated corridors and failed edges.

## Returns when

Return after verifying a useful new transition or objective-relevant route, determining that remaining candidate routes are blocked or exhausted, or encountering a state that requires orchestrator replanning.

## Instructions

Explore dungeon floors systematically using fresh game state, map data, and trajectory history. Maintain a working record of confirmed positions, traversed edges, blocked movement attempts, dead ends, and discovered transitions. Plan toward a specific unverified connector or objective-relevant route using the map; do not repeatedly traverse known corridors unless needed to reach that target. Treat map walkability as a hypothesis: after a failed move, mark that edge as blocked or uncertain and do not retry it unchanged. Distinguish floor connectors from exits and verify every transition and objective completion from fresh state. Avoid speculative route claims. Use short movement sequences and reassess after transitions, unexpected results, NPC obstruction, or battle interruptions. If no untested route remains, report the evidence and request replanning rather than loop.
