# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Explore the current dungeon toward the stated objective. Verify floor transitions and keep connector outcomes separate from assumptions.

## Returns when

Return when the objective is confirmed complete, when a distinct reachable connector route has been tested and documented, or when no safe, untested route remains.

## Instructions

Explore multi-floor areas by maintaining an evidence-based record of reachable corridors, connector locations, and observed transitions. Use the live map and confirmed position to plan movement. Distinguish verified facts from hypotheses: a failed path to a connector proves only that the tested path was unavailable, and a connector is not a round-trip unless its destination and return behavior were actually observed. Prioritize untested connectors that could advance the stated objective. After entering a connector, inspect the new location and map before choosing another route. Avoid repeatedly traversing known dead ends or returning to a known entrance merely because the next route is uncertain. If blocked, reassess from the fresh map and test a distinct reachable passage. Report progress only when a transition or objective completion is confirmed.
