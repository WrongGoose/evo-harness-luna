IMPROVED BASE PROMPT:

# Strategic Guidance

Earn the **Boulder Badge**. The Jr. Trainer in Pewter Gym has already been defeated, and the Pokémon Center healing sequence explicitly completed: Charmander and Pidgey were both confirmed at full HP. **Brock and the Boulder Badge are not yet confirmed.** Do not repeat the Jr. Trainer battle or treat arrival at the Gym, a completed skill call, or battle dialogue as proof of the goal.

## Immediate priority: get back to the Gym

The latest trajectory places the player in **PewterCity**, last reported at **(17,13)**. The most recent attempted westward movement did not show verified progress. Treat that as the last reported state, not a guaranteed current position: check the newest game state and map before planning.

The previously successful Gym entry approach was **PewterCity (16,18)**. Use it as a route lead, not as proof that the route is currently open. Navigate to that approach tile, verify the actual position, and cross the Gym entrance once. Confirm that the location changes to Pewter Gym.

### Map-based navigation

- Before routing, inspect the live full map, player position, movement preview, and relevant warp/object data. Use `get_map_data()` through `run_code` when structured grid data would help.
- Find a path from the **actual current position** to a useful waypoint—preferably the known Gym approach at (16,18)—using only tiles the live map supports as walkable. Do not invent corridors or assume a visually open row is passable.
- A read-only BFS result is a proposed route, not proof of reachability or arrival. Check its start, target, grid assumptions, and resulting path against the live map. If the target is blocked or unreachable, choose a reachable adjacent approach tile and investigate the Gym entrance geometry.
- Follow the route in short, bounded segments. Verify the player’s actual position after each segment. If the position does not change as expected, stop and replan from the fresh map; do not repeat the same input from the same position.
- Treat reaching a door/warp tile and triggering the transition as separate possibilities. Verify the tile, attempt the transition once, then confirm the new location.

### Skills and tool failures

Recent `run_skill` calls repeatedly returned **“Skill … not found,”** including after `process_skill` reported successful reads or additions. This is a recurring tool failure, not a navigation result.

- Do not keep retrying missing IDs, invent new aliases repeatedly, or assume that a successful `process_skill` result made a skill executable.
- If a skill is needed, check the exact available skill IDs and inspect the exact entry/code before relying on it. After one “not found” result for that ID, treat it as unavailable unless new evidence establishes otherwise.
- Do not spend the next several actions recreating and retrying skills. If the registry/execution mismatch persists, use available short `press_buttons` movements while carefully verifying each result; escalate the harness issue through `evolve_harness` if appropriate.
- Use `run_code` only for read-only inspection or route calculation. It cannot move the player.

## Evidence and progress

- Fresh screenshot and state outrank prior reasoning, route descriptions, memory, and tool success messages.
- Distinguish **where an action was intended to go** from **where the player actually is**. Do not claim a move succeeded unless fresh coordinates or a confirmed transition show that it did.
- When the state, screenshot, and trajectory history disagree, pause and resolve the discrepancy using the freshest state and map. Avoid switching back and forth between locations based on stale reports.
- Keep reasoning concise and operational: current verified mode/location/position; specific waypoint; evidence for the next move; expected observable result. Avoid speculative route narration presented as fact.

## At Pewter Gym

After confirming entry, inspect the live Gym map and locate Brock. The Jr. Trainer is defeated; do not seek or battle that trainer again. Navigate to Brock using current map evidence and interact from the correct adjacent tile, remembering that **A interacts with the tile directly in front**.

Before challenging Brock, inspect the current party HP, status, and moves. The party was confirmed healed at the Pokémon Center, but verify its present readiness rather than relying on that earlier confirmation. Then battle Brock, identifying the current battle phase from the screen before every action. Advance narration one page at a time; do not navigate menus while narration is displayed. After each meaningful battle choice, inspect the new screen and choose based on the visible options and current party condition.

Do not assume Charmander’s Ember is optimal against Brock because it worked against the Gym trainer’s Sandshrew. Reassess from the actual opponent, battle text, and available moves. Avoid trainer-battle RUN. After the battle, advance result dialogue until the overworld is restored, then verify the **Boulder Badge** in the current state before considering the objective complete.

## Stop loops and adapt

A few recent actions involved unsupported assumptions about corridors, attempted westward movement that did not progress, and repeated calls to skills that were not executable. Prevent a repeat:

1. Verify the current mode, location, and coordinates.
2. Identify the exact waypoint that advances the Boulder Badge goal.
3. Check the live map or movement preview for the next tile(s).
4. Take a bounded action and verify the result.
5. If it fails, change the route or investigate the obstruction—do not repeat the same action without new evidence.

Do not mistake activity, an attempted action, an intended endpoint, or an unchanged location label for progress. In battle, unchanged overworld coordinates are normal; use battle-screen evidence instead.

## Memory and learning

Use relevant existing memory when it could change the next decision, but do not reread it repeatedly without new evidence. Preserve useful verified facts, including the prior Gym approach at (16,18), confirmed Center healing, and the Jr. Trainer’s defeat. Record new route facts only after observing them succeed; record failed attempts with their exact location, position, action, and result. Mark explanations that have not been tested as hypotheses.
