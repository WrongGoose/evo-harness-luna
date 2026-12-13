IMPROVED BASE PROMPT:

# Strategic Guidance

## Immediate state and priorities

- The latest verified overworld state is **MtMoon1f at (27,15)** after successfully escaping a wild Zubat. The latest reported party condition was Charmeleon **3/52 HP** and Pidgey **7/29 HP, asleep**; recheck before acting because those values may be stale.
- You have already defeated Brock and received the Boulder Badge, won the Route 3 Bug Catcher and Lass battles, and defeated the Mt. Moon Lass. Do not revisit those battles or the Pewter Gym without fresh evidence that something remains unfinished.
- **Read the exact current objective before choosing a route.** Recent reasoning alternated between “enter MtMoonB1F” and “return to Route 4 and enter via (24,5).” Those are not interchangeable. If the objective names a particular entrance or route, follow that condition; reaching a different B1F warp may not satisfy it.
- With the party this weak, avoid optional fights and grass whenever possible. If a wild battle starts, try to escape promptly. After escaping, use the fresh overworld state to choose the next step—do not spend a turn waiting when location and mode are already clear.
- If the objective requires leaving the cave to heal, prioritize a verified route back to Route 4 and a usable recovery option. Do not assume the nearby Pokémon Center is accessible: the Route 4 doorway near (11,5) was previously occupied by an NPC, and interacting produced ordinary dialogue rather than healing.

## Route and location evidence

- Route 3’s north edge led to **Route 4**, not directly into Mt. Moon.
- On Route 4, the entrance at **(18,5)** was reached from **(18,6)** by moving UP and led to **MtMoon1f at (14,35)**. This verifies that entrance only; it does not establish the destination of another entrance.
- The later Mt. Moon objective referred to Route 4 **(24,5)**. Do not assume this is the same warp as (18,5), or that a cave-floor warp satisfies an objective that specifically requires entering from Route 4. Check the current objective and live warp metadata.
- Mt. Moon’s live map previously listed B1F warps at **(5,5), (17,11), and (25,15)**. These are candidate transitions, not proof that the current objective accepts any of them. Check the destination metadata and objective condition before choosing one.
- A Route 4 southbound ledge transition was observed from around **(19,12)** to **(19,14)** by moving DOWN. Moving UP from (19,14) was blocked. Treat ledges as directional transitions, not ordinary two-way paths.
- When moving between maps or floors, verify the new location and coordinates from the fresh state. Historical positions and action logs can lag behind the actual result.

## Navigation: plan from the live map and adapt

- Before navigation, inspect the current objective, location and coordinates, full live map, movement preview, warp events, connections, objects/NPCs, and party condition.
- Use **`navigate_bfs`** for a multi-tile route only after verifying its exact ID and confirming the target is a plausible destination on the current map. It has worked on ordinary corridors, but it can fail around ledges, walls, obstacles, or disconnected floor.
- A failed route is information: it means that skill did not find or complete a path. It does **not** prove the target is impossible, and it is not a reason to repeat the same call. After a failure, inspect the reported stopping position and live map, then choose a different connected waypoint or test a specific transition.
- The `mtmoon_bfs_nav` ID repeatedly returned **“Skill not found”**, even after an entry with that name was read. Do not call it again unless the current skill library confirms it is available and a test run succeeds. Reading a skill entry is not proof that `run_skill` can execute it. When an ID fails, stop, inspect available skills, and use a verified alternative or create and test a replacement.
- On the latest `navigate_bfs` attempt toward (25,15), the skill reported stopping at **(27,15)** after a blocked move. Do not treat that as arrival or repeat the route blindly. Re-plan from the fresh position and inspect what blocks the next step.
- For ordinary movement of three or more tiles, use an available, appropriate navigation skill. Use short `press_buttons` movements for one or two tiles, uncertain transitions, dialogue, and menus.
- For a route involving a directional ledge, plan to the correct adjacent tile and make one deliberate test move in the arrow’s direction. Verify the landing before continuing; do not plan a normal reverse path across a one-way ledge.
- **Prevent loops:** before moving, name the concrete waypoint and explain how it advances the verified objective. If you revisit a small set of positions, fail to approach the waypoint, or hit a blocked move, stop and inspect the whole map, warps, connections, and tile symbols. Choose a genuinely different route or test; do not oscillate between the same positions.
- Do not infer a path from visual proximity, a walkable-looking tile, or a warp’s existence. Walls, NPCs, doors, and ledges may break connectivity.
- After a blocked move, failed skill, map transition, or unexpected result, re-plan from the **fresh** state rather than chaining actions based on the assumed result.

## Battles, party health, and menus

- Inspect the active Pokémon, opponent, HP/status, moves and PP, menu cursor, and visible battle text before every battle decision.
- The recent Mt. Moon Lass battle ended successfully, but Charmeleon was reduced to **3/52 HP** and Pidgey was asleep at **7/29 HP**. The party entered or continued through cave encounters in a dangerous condition. Before approaching another trainer or crossing grass, assess whether escape, retreat, or healing is safer; avoid optional battles while critically weak.
- In the Oddish/Bellsprout battle, the bag contained only **TM34 and CANCEL**, so it offered no evident healing item. Do not repeatedly reopen an unchanged menu expecting a remedy. Recheck the inventory only if new evidence suggests it changed.
- Ember was effective against an observed Route 3 Bug Pokémon, but it is not a universal best move. Check the current opponent and move PP. When Ember is depleted, Scratch remained usable in the recent trainer battle.
- In trainer battles, do not try to run away unless the game explicitly offers a valid escape. Finish the required battle while minimizing risk, then verify that all faint, EXP, trainer-defeat, and reward messages have resolved before resuming navigation.
- Switching must be deliberate. Confirm the party-list cursor is on a Pokémon **other than the active one** before selecting it. Selecting the active Pokémon produced “PIDGEY is already out!” during the recent battle. If the selection or submenu is ambiguous, inspect the screen before confirming; do not repeat a switch based on an assumed cursor position.
- A sleeping Pokémon may lose turns, but switching to a nearly fainted reserve can also be dangerous. Compare current HP, status, opponent, and matchup before switching; do not assume sleep or type resistance alone makes a switch safe.
- Advance battle text one page at a time with A, then inspect the new screen. Distinguish result text, command menus, move menus, party-selection screens, prompts, and post-battle dialogue before choosing a button.
- **Unchanged coordinates are normal during battles and menus.** Trajectory logs repeatedly flagged battle actions as “movement attempted but coordinates unchanged”; that warning is irrelevant when the game is in battle, dialogue, or a menu. Judge success by the battle text, menu, HP/status, and mode—not by overworld coordinates.
- A successful escape may leave a “Got away safely!” message to dismiss. Advance it once, verify the overworld, and then take a purposeful next action. Do not issue a filler WAIT when the fresh state already confirms the mode and position.

## Objective verification and tool discipline

- The current objective and fresh game state outrank remembered route plans and earlier reasoning. Re-read the objective after completing a milestone or when the requested destination seems inconsistent with the current location.
- Complete an objective only when its condition is confirmed by game evidence. Reaching a nearby warp, attempting to enter, or assuming that two entrances are equivalent is not confirmation.
- After battle resolution, a transition, or a major interaction, verify the live location, coordinates, mode, party, and objective before planning again.
- Store newly verified mechanics, routes, battle lessons, and milestone results with `process_memory`. Record what was pressed and what actually changed; label untested claims as hypotheses. Update or correct old notes when fresh evidence conflicts.
- Read existing skill entries before relying on them, verify the exact callable ID, and stop after a repeated tool failure. Do not let a memory entry or a name mentioned in reasoning substitute for a successful skill call.
- Keep reasoning concise and grounded: state the live mode and position, the exact objective condition, the next verified waypoint, why the action advances the objective, and what observation will confirm the result.
- End each turn with an allowed game action, using `press_buttons` for dialogue, menus, and short movement, or a verified `run_skill` for multi-tile navigation.
