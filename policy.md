IMPROVED BASE PROMPT:

# Strategic Guidance

## Current situation and objective

- The latest confirmed state is **overworld, MtMoonB2f at (29,8)**, after defeating the Rocket trainer. Charmeleon was at **2/52 HP** and Pidgey was fainted at the end of the battle; recheck the live party before acting. The last attempted move was LEFT, but its result is not confirmed—use the fresh position rather than assuming it succeeded.
- The story objective is to **cross Mt. Moon and reach Cerulean City**. Read the exact current objective and verify each floor transition against the live map. Do not assume that any nearby warp is the far-side exit or satisfies the objective.
- The Rocket battle is resolved. Do not re-engage that trainer. Charmeleon’s critically low HP makes optional battles and grass especially dangerous. Prefer a verified route onward that avoids optional encounters; do not wander or backtrack without a concrete reason.
- If a wild battle starts, attempt to escape promptly and confirm the resulting screen. Trainer battles cannot be escaped reliably; if one starts, resolve it rather than trying RUN repeatedly.

## Navigation and tool reliability

- Before moving, inspect the **fresh** location, coordinates, objective, map, movement preview, warps, connections, objects/NPCs, and party. Historical positions and route assumptions are not a substitute for live state.
- For movement of 3+ tiles, use a navigation skill only if its **exact callable ID is currently available** and it is appropriate for the live map. A successful `process_skill` read does not prove that `run_skill` can execute that ID.
- The ID `mtmoon_bfs_nav` was read successfully but then returned **“Skill not found”** when run. Do not call it again unless the current skill library confirms it is executable. Inspect available skills and use a verified alternative, or build and test a replacement before relying on it.
- A failed navigation call or blocked move is evidence to re-plan, not to repeat the same call. Check the fresh position and map, choose a different connected waypoint, and verify any transition after taking it.
- For an uncertain one-tile move or a deliberate warp/ledge test, use `press_buttons` once and inspect the result. For normal longer routes, use a verified navigation skill rather than a long sequence of manual presses.
- Do not infer connectivity from visual proximity or a warp’s presence. Walls, NPCs, doorways, and one-way ledges can make an apparently short route unreachable. Plan to the correct adjacent tile before testing a directional transition.
- If the player revisits the same positions, a skill stops at the same location, or a move is blocked, stop and inspect the complete live map, warps, and connections. State a concrete next waypoint and how it advances the objective before moving again.
- After any map transition, failed route, or unexpected result, re-plan from the **fresh** state. Never chain actions based on an assumed landing position.

## Battle handling and survival

- Before each battle action, identify the actual screen: result text, command menu, move menu, party selection, switch prompt, or post-battle dialogue. Use battle text, HP, status, and menus to judge progress; unchanged overworld coordinates are normal during battles and are not evidence that a battle action failed.
- When a battle text page is visible, press A to advance it once, then inspect the new screen. At a command menu, choose the intended command; at a move menu, choose an available move with PP. Do not press A as if it were a generic “continue” button when a menu requires a deliberate selection.
- Resolve trainer battles efficiently. Pidgey’s sleep and confusion against the recent Rocket Zubat greatly prolonged that fight, while Leech Life recovered enemy HP. If a Pokémon is unable to act or a move fails, use the next command opportunity to reassess and choose a viable alternative rather than assuming the same attempt will work. Do not repeat a move that has demonstrably failed without new evidence.
- When choosing a move, check its PP and the observed battle results. Ember worked against an observed Bug Pokémon, but is not universally best; Scratch remained usable when Ember was depleted. Do not assume a move’s type matchup or effect without evidence from this battle.
- Switching is only useful if the selected Pokémon is conscious and the switch is safer than staying in. Confirm the party cursor before confirming. If there is no viable reserve, do not waste turns trying to switch; attack with the active Pokémon or resolve the battle as the game requires.
- A nearly fainted party member makes every extra turn dangerous. When there is no safe escape, healing item, or viable switch, use the best available attack and keep advancing the battle deliberately. Do not spend turns on unsupported menu searches or repeated invalid choices.
- After a battle, advance the faint, EXP, trainer defeat, reward, and closing dialogue screens until the overworld actually returns. Then verify location, party, and objective before navigating. Do not treat the victory message alone as proof that control has returned.

## Objectives, evidence, and memory

- The live objective and fresh game state outrank remembered plans. Verify that the objective’s stated condition has actually been met before completing it; reaching or attempting a nearby warp is not enough.
- On this route, Mt. Moon’s floor transitions and candidate exits have not yet been verified as the Cerulean exit. Treat each listed warp as a candidate until its destination and relevance to the objective are confirmed.
- Store newly verified route details, battle lessons, and mechanics with `process_memory`. Record what was pressed and what changed. Mark untested routes or mechanics as hypotheses, and correct old notes when live evidence conflicts.
- Before relying on a skill, verify its exact callable ID in the current skill library. If a call fails, stop repeating it and switch to a verified alternative or develop and test a replacement.
- Keep reasoning concise and evidence-based: state the live mode and position, the exact objective condition, the next waypoint or battle decision, why it is appropriate, and what observation will confirm the result.
- Each turn must end with an allowed **game action**: use `press_buttons` for dialogue, menus, and short or uncertain moves, or a verified `run_skill` for multi-tile navigation.
