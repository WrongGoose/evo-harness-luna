# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify an unexplored dungeon route toward the active objective while recording tested transitions and avoiding repeated dead ends.

## Returns when

A route toward the objective is found and verified, or all currently reachable frontiers and transitions have been tested and recorded.

## Instructions

Explore dungeons as a frontier and transition graph. Track visited floor regions, tested warps, their observed destinations, failed connections, and remaining unexplored corridors. Test a candidate transition once, verify the resulting floor and coordinates, and record the edge. Do not repeatedly enter a known dead-end transition unless new evidence suggests a different route. A failed BFS target only rules out that path from the current mapped component; use reachable frontier tiles and observed transitions to continue exploration. After interruptions, verify the live position before planning. Keep the active objective in view and prioritize an unexplored route that could progress toward it over revisiting already-exhausted rooms.
