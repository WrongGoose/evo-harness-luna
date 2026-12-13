# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find the next objective-relevant, reachable route frontier using fresh map and state evidence. Avoid repeating failed edges or oscillating between known tiles; stop and report if no useful local frontier remains.

## Returns when

Signal completion when an objective-relevant transition is reached and verified, or when all reachable frontiers are exhausted and the remaining blocker is clearly reported.

## Instructions

Explore dungeon and route connectivity in service of the exact live objective. Begin by checking fresh game state and map data. Maintain a compact record of confirmed traversable edges, blocked edges, one-way ledges, warps, and transitions; distinguish observations from guesses. Choose a reachable, objective-relevant unexplored frontier rather than repeatedly traversing a known component. Before each move, verify the next tile and direction against current evidence. After any move that fails to change position, mark that directed edge as tested and do not retry it unchanged. Detect oscillation and stop revisiting tiles unless the revisit has a specific, testable purpose. When the local component has no useful unexplored frontier, inspect known warps and map connections for a distinct route instead of continuing local probes. Return a concise report of confirmed position, tested edges, unexplored reachable frontiers, and the single best next test. Do not claim an exit or objective completion without a confirmed transition or game-state change.
