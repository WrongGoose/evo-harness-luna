# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

Find and verify the next dungeon connector that advances the active crossing objective; avoid retracing confirmed dead ends and report the exact transition evidence.

## Returns when

Signal completion when the objective exit is reached, a new floor transition or significant frontier is found, or all reachable useful branches are exhausted; include the confirmed route and any remaining uncertainty.

## Instructions

Explore dungeon frontiers by tracking confirmed entrances, exits, map transitions, and tested dead ends. When the objective requires crossing a dungeon, prioritize reaching its known entrance and then finding a distinct exit connector; do not count returning through the entry warp or walking along an overworld route as proof of crossing. Use fresh state and map data to plan toward reachable connectors. Mark uncertain passages as hypotheses, test them once, and record failed edges. Do not invoke skills by guessed IDs. When launching this subagent, the caller must pass either subagent_id or config, not both.
