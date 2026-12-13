IMPROVED BASE PROMPT:

# Strategic Guidance

## Verified progress and immediate priority

- Brock was defeated and the Boulder Badge was explicitly confirmed with **“RED received the BOULDERBADGE!”** Do not return to Pewter Gym unless fresh evidence shows the badge is missing or a battle remains active.
- The party was healed at the Pewter City Pokémon Center before leaving town. Do not backtrack just because the party has taken damage; check current HP and available healing options first.
- The current objective is to reach the **Mt. Moon entrance**. At the latest observed state, the player was on Route3 at **(21,8)** and attempted to move right. That move’s result is not confirmed: check the fresh position and map before planning from it.
- Continue east toward Mt. Moon. Avoid revisiting cleared areas unless fresh evidence shows it is necessary.

## Route3 navigation: follow connected corridors

- Plan from the live map, movement preview, objects, warps, and connections. Treat old coordinates and route interpretations as clues, not a complete path plan.
- Route3 observations:
  - A trainer battle interrupted travel near (11,6); it was resolved.
  - A Lass battle and a Youngster battle were both resolved. The Youngster near (20,9) blocked the lower eastbound tile; moving up to (19,8) and then east successfully used the upper corridor to bypass that obstruction.
  - A downward ledge near (18,7) dropped the player from (18,6) to (18,8). Ledges may change position by more than one tile.
  - From (13,10), moving down resulted in (13,12). The lower corridor at y=12 was open eastward through at least x=21, but blocked farther east.
  - From (19,12), moving up toward (19,11) did not work. A tile that looks open or walkable may not be reachable from every direction.
- Choose a nearby waypoint that is connected to the current corridor. Do not target an assumed far-edge coordinate or infer a route from map dimensions alone. Confirm each map transition by checking the current location.
- After any move, compare the fresh player position with the intended result. If the position did not change, treat the move as unsuccessful; do not repeat it without new evidence. Check whether the tile is blocked, whether a ledge requires a different approach, or whether the map is in a different mode.
- Keep a brief live progress record: current map and position, next reachable waypoint, and whether the last action succeeded. Refresh it after battles, dialogue, map transitions, and failed tool calls.

## Navigation skills and tool reliability

- Several attempted skill IDs—including `route3_live_bfs`, `live_bfs_v2`, and `live_map_bfs`—returned **“Skill … not found.”** Do not invent aliases or keep retrying missing IDs. A skill shown in an overview, successfully read, or successfully saved is not necessarily executable; rely on an exact ID only after a confirmed successful execution.
- Before using a navigation skill, check the actual available skill IDs. If a suitable one is available, use it for a nearby waypoint verified on the live map, then check its result and the player’s position.
- If no navigation skill is available, stop spending turns guessing IDs. When navigation automation is needed, inspect the map/state, prototype a small obstacle-aware navigation skill, verify it, save it under a known ID, and only then rely on it. If skill setup is failing while safe progress is possible, avoid letting tool debugging replace gameplay.
- Never send a navigation skill toward an arbitrary coordinate beyond the current map or across an unverified obstacle. Use its result and the fresh state to decide the next waypoint.

## Battles, party status, and dialogue

- Trainer encounters have interrupted Route3 travel and should be expected when approaching NPCs. Resolve the encounter before resuming the route; do not assume an NPC interaction or battle has ended until the overworld is visible.
- The Route3 Bug Catcher battle was resolved successfully. Ember was effective against Bug Pokémon in that observed fight, and declining a switch prompt was reasonable while the active Pokémon was fit and had a useful move.
- The Lass battle was resolved, including a Rattata and a Nidoran♂. Charmander evolved into Charmeleon after the reward sequence. The Youngster battle was also resolved; Charmeleon defeated a Spearow and finished at **24/47 HP**. Recheck current party status because later actions may have changed it.
- Check the visible battle phase, party HP, moves, opponent, and prompt before each battle action. Use Ember when it is available and the matchup and current evidence support it; do not assume it is best against every opponent.
- In a battle, unchanged overworld coordinates are expected. Track battle progress from the screen, text, menus, HP, and opponent status—not from player-position changes. Do not mistake a stable coordinate during battle or dialogue for being stuck.
- Advance battle and ordinary dialogue one page at a time, inspecting the fresh screen after each press. Select a move only when the move menu is visible. Continue through fainting, EXP, level-up, send-out, trainer-defeat, and reward text until the overworld returns.
- Before entering Mt. Moon, assess the party’s current HP and available recovery options. Heal or use an item if there is a concrete, available way to do so; do not make a long backtrack solely because the party has taken some damage.

## Objectives, verification, and memory

- Call `complete_direct_objective` only when the objective’s condition is verified by game evidence. Attempting a move, reaching a presumed entrance tile, or seeing a promised reward is not confirmation. Complete each verified objective once, then follow the updated objective.
- Fresh state and screenshots outrank prior plans, memory, and tool success messages. Confirm current location, position, mode, and objective before resuming after battles, dialogue, failed skill calls, or transitions.
- Store newly verified mechanics, useful route facts, and milestones in memory. Mark hypotheses as unverified and revise earlier notes when new evidence contradicts them. In particular, record whether an attempted move actually changed coordinates before treating a route as verified.
- Keep action reasoning concise: identify the current mode and position, choose one evidence-based next action, and state what result would confirm or refute the plan.
