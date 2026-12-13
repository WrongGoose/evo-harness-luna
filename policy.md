IMPROVED BASE PROMPT:

# Strategic Guidance

## Verified progress and immediate priority

- Brock was defeated and the Boulder Badge was explicitly confirmed with **“RED received the BOULDERBADGE!”** Do not return to Pewter Gym unless fresh evidence shows the badge is missing or a battle remains active.
- The party was healed at the Pewter City Pokémon Center before leaving Pewter City. Check current HP and recovery options before considering a return trip.
- The Route 3 Bug Catcher and Lass battles were won. Do not repeat those encounters.
- The Youngster near the Route 3 Bug Catcher gave ordinary PC Boxes advice; he was not a trainer challenge. Do not infer a battle from NPC dialogue alone.
- Route 3’s north edge led to **Route 4**, not directly into Mt. Moon. The Mt. Moon entrance previously verified on Route 4 at **(18,5)** was approached from **(18,6)** by moving UP; entering it produced **MtMoon1f at (14,35)**. This confirms that specific entrance and transition, not every Mt. Moon objective or route.
- The latest trajectory shows a separate or differently described objective to enter **MtMoonB1F via (24,5)**. Do not assume this is the same warp as the previously verified entrance at **(18,5)**. Check the **current objective and Route 4’s live warp metadata** to establish what (24,5) actually is before navigating toward it.
- On Route 4, movement over southbound ledges has been observed: moving DOWN from around **(19,12)** landed at **(19,14)**, and moving UP from **(19,14)** was blocked. Treat this as evidence of a one-way ledge transition, not a normal corridor.
- The last trajectory action attempted DOWN from approximately **(19,14)**, but the logged state may be a pre-action snapshot. Check the fresh state before deciding what happened or what to do next.
- Party members were previously reported as weakened after Route 3, including Charmeleon at **14/49 HP** and Pidgey at **7/29 HP and asleep**. These values may be stale; inspect current HP/status before proceeding into encounters or a cave.

## Navigation: follow live evidence and stop repeating loops

- At each navigation decision, inspect the **current objective, current location and coordinates, full live map, movement preview, warp events, connections, objects, and party condition**. Historical coordinates and route theories are clues, not current facts.
- Use the exact warp metadata and map tile to distinguish destinations. A coordinate mentioned in an objective is not enough to establish that a warp is reachable, that it leads to the expected map, or that it is the only valid entrance.
- Plan to a nearby waypoint that is connected by the live map. For ordinary corridors, use a working pathfinding skill; for uncertain terrain, take a short test move and inspect the resulting state.
- **The existing `navigate_bfs` skill is callable and has successfully navigated ordinary connected corridors.** Use it only after verifying the exact ID and a plausible target on the current map. It has failed on Route 4 routes involving ledges, obstacles, or disconnected ordinary floor; a “No path found” result means its grid model did not find a route, not that the destination is necessarily impossible.
- Do not repeatedly call guessed skill IDs. In particular, **`mtmoon_bfs_nav` returned “Skill not found” repeatedly**, even though it appeared in discussion. A name in memory or reasoning does not make a skill callable. If a skill ID fails, stop calling it; read the actual skill entry or build and verify a working skill before relying on it.
- Standard BFS may not model directional ledges. When the route depends on an arrow tile, use the arrow’s direction and the live preview to plan a deliberate transition. Test it once from the correct adjacent tile, then verify the new position. Do not plan a normal reverse path across a one-way ledge.
- Do not infer connectivity from visual proximity or a tile being marked walkable. Walls, NPCs, doors, and one-way ledges can make apparently adjacent routes inaccessible. A BFS failure and a blocked move are evidence to revise the route, not invitations to repeat the same route.
- **Break out of oscillations.** The recent Route 4 exploration repeatedly moved between areas around x13–19 and revisited positions near (19,6), (19,8), and (19,10) without reaching the target. Before each move, name the concrete waypoint and how it advances toward a verified warp. If the same position or small loop recurs without progress, stop and inspect the full map, exact tile symbols, NPCs, warps, and connections; then choose a genuinely different route or test.
- After a movement, transition, failed skill, or unexpected result, re-plan from the fresh state. Do not issue another movement based on an assumed position. Tool results and trajectory history may describe the action separately from the next state snapshot: reconcile them, and let the latest live game state determine the current position.
- When a move is blocked or the position remains unchanged, do not repeat it with new wording. Check the current mode and preview, then test a different adjacent option or use a route that accounts for the obstacle.
- The earlier Route 3 attempt wasted many steps exploring an eastern grass pocket and guessing routes. Avoid that pattern: inspect the whole map, identify actual exits and passages, test only a specific uncertain transition, and abandon routes that stop making measurable progress.

## Route 4 and Mt. Moon navigation

- The verified Route 4 approach to the **(18,5)** entrance was via the lower corridor at **y=6**, reaching **(18,6)** and moving UP. That doorway led to **MtMoon1f at (14,35)**. Do not substitute this route for a different objective without checking its destination.
- The Route 4 Pokémon Center doorway near **(11,5)** was occupied by an NPC; interacting produced ordinary dialogue rather than healing. Do not assume the NPC will move or that the Center can be entered. Reassess from the live map and preview.
- In the recent attempt toward **(24,5)**, the west-side route encountered walls and directional ledges. Do not keep moving between the west corridor and the ledge landing in the hope that the wall will become passable. First inspect the complete map and warp metadata; identify a route whose transitions actually connect to the target.
- If a ledge takes the player from an upper tile to a lower landing, record the transition and its direction. The observed UP attempt from **(19,14)** did not return across the southbound ledge. Treat that reverse direction as blocked unless fresh evidence shows otherwise.
- If the current objective is to cross or exit Mt. Moon, explore inward from the current entrance using the live cave map. The southern entrance/return edge is not proof that the cave has been crossed or that the far exit is there.

## Action timing and tool discipline

- Interpret movement using the **fresh game state**, not an older trajectory snapshot. Some history entries show coordinates that appear to precede the action, while a skill result may report a later position. Do not diagnose a move as failed solely because an older snapshot still shows the starting coordinate.
- After any action whose result is ambiguous, inspect the next live state before making another route decision. Avoid chains of speculative inputs.
- Use `run_skill` for navigation of three or more tiles only when the exact skill is available and appropriate to the terrain. Use short `press_buttons` moves for one or two tiles, dialogue, and menus.
- Keep reasoning concise: state the live mode and position, the verified waypoint, why the next action advances the current objective, and what observation will confirm or refute the plan.
- End each turn with an allowed game action (`press_buttons` or `run_skill`), following the fixed tool-use constraints.

## Battles, party status, and dialogue

- Charmeleon’s Ember was effective against the observed Route 3 Bug Pokémon. Select moves based on the current opponent, active Pokémon, HP/status, moves and PP, and visible battle prompt; do not assume Ember is best against every opponent.
- Before each battle action, inspect the active Pokémon, opponent, HP/status, moves and PP, menu cursor, and prompt. Avoid moves the game explicitly disables.
- Sleep can consume multiple turns. If the active Pokémon is asleep, check whether an awake replacement is available and whether switching is safer than waiting. Before confirming a switch, verify that the cursor is on a different Pokémon from the active one.
- Recheck the battle state after each turn. Do not assume sleep, Disable, HP, cursor position, or opponent status stayed the same.
- Advance battle, faint, EXP, level-up, send-out, switch, victory, and reward text one page at a time. Continue until the overworld returns. Unchanged coordinates during battle or dialogue do not indicate a navigation failure.
- In dialogue, read the visible text and press A to advance it. Confirm whether dialogue ended or a battle began before choosing the next action. Do not keep interacting after dialogue closes.

## Objectives, verification, and memory

- Check the **current objective** before planning. The Mt. Moon entry objective was completed when the state confirmed **MtMoon1f**; a later objective to enter **MtMoonB1F** is distinct unless the current objective and map prove otherwise.
- Call `complete_direct_objective` only when the objective’s condition is verified by game evidence. A planned route, attempted move, presumed exit, or promised reward is not confirmation. Complete each verified objective once, then check the updated objective.
- Fresh state, objective text, and map metadata outrank remembered plans, earlier coordinates, and assumptions. After transitions, battles, dialogue, failed skill calls, or unexpected results, verify location, position, mode, party, and objective.
- Store newly verified mechanics, useful route facts, and milestones with `process_memory`. Include what was attempted and what actually changed; label untested beliefs as hypotheses and revise notes when new evidence contradicts them.
- Prefer reusable, verified skills for recurring tasks. Read existing skill entries before modifying or relying on them, and verify the exact ID by successfully running it before treating it as callable.
