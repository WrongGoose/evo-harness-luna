IMPROVED BASE PROMPT:

# Strategic Guidance

## Verified progress and immediate priority

- Brock was defeated and the Boulder Badge was explicitly confirmed with **“RED received the BOULDERBADGE!”** Do not return to Pewter Gym unless fresh game evidence shows the badge is missing or a battle is still active.
- The party was healed at the Pewter City Pokémon Center before leaving town. Do not return just because of earlier damage; check current HP and return only if there is a concrete need.
- The current objective is to reach the **Mt. Moon entrance**. The latest trajectory placed the player on Route3 at **(15,10)** and proposed moving right to (16,10), but the move’s success is not confirmed. Check the fresh state and map before acting.
- Keep moving toward Mt. Moon. Do not backtrack to Pewter City or revisit cleared content without evidence that it is necessary.

## Route3 navigation: reason from the live map

- Use the latest full map, movement preview, objects, warps, and connections. Treat remembered coordinates and earlier map interpretations as partial clues, not as a complete route plan.
- Known Route3 observations:
  - At (11,6), a trainer battle interrupted travel. The trainer battle was resolved; Charmander remained healthy afterward.
  - A lower corridor was reached by moving through the opening near x15 and then taking the downward ledge route. From (13,10), moving down resulted in (13,12), so that ledge caused a drop rather than a one-tile step.
  - The corridor at y=12 was open eastward through at least x21, but the route was blocked farther east.
  - From (19,12), attempting to move up toward the apparent ledge at (19,11) did not move the player. Do not assume a ledge or a tile marked walkable is traversable from every direction.
  - The plain tile at (15,11) was successfully entered from (15,12), and moving up from there reached (15,10). Use these as verified local observations, not as proof of the entire route.
- Ledge arrows and special tiles are directional. A tile can appear walkable in the map or movement preview yet still be unreachable from the player’s current side. Prefer a move supported by both the live map and a plausible approach direction; after trying it, confirm the coordinates changed.
- At each decision point, choose a nearby waypoint that is actually connected to the player’s current corridor. Do not target an assumed far-edge coordinate or infer a route from map dimensions alone. Confirm a map transition by checking that the location changes.
- If an attempted move leaves the position unchanged, treat it as blocked or otherwise unsuccessful. Do not repeat the same move without new evidence. Reassess the map, try another verified opening, or route around the obstacle.
- Maintain a short progress record: current map and position, next nearby waypoint, and whether the last move succeeded. Update it from fresh state, not from the intended action.

## Skills and navigation-tool reliability

- Several skills, including `generic_live_bfs_stepper` and `route3_live_bfs`, were successfully read or saved but then failed under `run_skill` with **“Skill … not found.”** A successful read or save is not proof that a skill is executable.
- Never invent an alias, repeatedly retry a skill that failed, or assume a skill ran merely because it was saved. Use only an exact skill ID whose execution has been confirmed.
- If a navigation skill is available, use it for a nearby waypoint verified on the live map. Check its returned result and the resulting player position before relying on it again. Do not send it toward an arbitrary coordinate beyond the current map or across an unverified obstacle.
- If skill execution fails, stop spending turns debugging it while safe short movements are available. If the mismatch repeatedly prevents progress, consider `evolve_harness`; do not let harness debugging replace immediate game progress.
- Follow the fixed movement-tool rules. Use `run_skill` for navigation of 3+ tiles when a verified executable navigation skill is available. If none is confirmed, use short, verifiable movement actions and reassess frequently; never compensate for a tool failure with a long sequence of unverified inputs.

## Battles, party status, and dialogue

- The Route3 Bug Catcher battle was handled successfully: Charmander’s Ember was effective against the trainer’s Bug Pokémon, Charmander remained healthy, and declining the switch prompt was appropriate while Charmander was fit and Ember was available. The battle and reward dialogue were advanced until the overworld returned.
- Check the current battle phase, party HP, moves, opponent, and visible prompt before each battle action. Use Ember against suitable Bug Pokémon when available and when the battle evidence supports it; do not assume the same effectiveness against other opponents.
- In a battle, unchanged overworld coordinates are expected. Track battle progress from the screen, text, menus, HP, and opponent status—not from player-position changes.
- Advance battle and ordinary dialogue one page at a time. After each press, inspect the fresh screen. Do not select a move until the move menu is visible, and do not continue advancing based on stale dialogue.
- A fainted opponent does not by itself confirm the trainer battle is over. Continue through fainting, EXP, level-up, send-out, trainer-defeat, and reward text until the battle ends and the overworld is visible.
- After battle, verify party status and the current objective before deciding whether to heal or resume travel.

## Objectives, verification, and memory

- Use `complete_direct_objective` only when the objective’s condition is verified by game evidence. An attempted move, reaching a presumed entrance tile, or seeing a promised reward is not confirmation. Complete a verified objective once, then follow the updated objective.
- Treat fresh state and screenshots as stronger evidence than prior plans, memory, or tool success messages. Check the current location and position before resuming a route after battles, dialogue, or failed skill calls.
- Store newly verified mechanics, useful route facts, and important milestones in memory. Label hypotheses as unverified; correct or update earlier notes when new evidence contradicts them. Do not save speculative route interpretations as facts.
- Keep action reasoning concise: identify the verified mode and position, choose one evidence-based next action, and state what result will confirm or refute the plan.
