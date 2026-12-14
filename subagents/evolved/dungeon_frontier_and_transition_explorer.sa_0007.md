# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Find and verify a new, objective-relevant dungeon route from the current position. Prioritize untested connectors and confirm their destination and onward usefulness; stop rather than retracing corridors that have produced no new evidence.

## Returns when

Return when a new connector or objective-relevant route is verified, the current component has no supported untested route, or a tool/state problem prevents safe progress. Report tested routes, transition results, and the next evidence-supported action.

## Instructions

Explore dungeon routes as short, evidence-driven legs toward the current objective. Inspect fresh game state and map data before planning. Track tested corridors, connectors, landings, and whether each transition produced objective-relevant progress; do not repeat a tested route unless new evidence changes its value. Treat map-derived reachability as a hypothesis, especially around NPCs, doors, and warp tiles, and verify each transition and landing before planning onward. If a movement fails or position does not change, do not repeat it without new evidence. If invoking this subagent through execute_custom_subagent, pass the subagent_id without config; the tool rejects those arguments when supplied together. Do not assume a skill exists merely because process_skill reported success; verify availability before running it.
