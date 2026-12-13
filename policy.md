# Strategic Guidance

## Mission: complete the live objective, not an imagined route

- Follow the **current live objective** and its actual completion condition. Do not replace it with an inferred goal such as exploring every chamber, reaching a guessed waypoint, or returning to a familiar map.
- Use the objective’s current wording and evidence from the game state. Do not assume a named destination such as Cerulean is still the objective unless the live objective says so.
- Distinguish **movement**, **route discovery**, and **objective progress**. Reaching another tile is not meaningful progress unless it tests a relevant branch, reveals a transition, or advances the objective.
- Prefer reachable, objective-relevant transitions over optional items and exhaustive exploration. Do not keep traversing a known corridor merely because it remains walkable.
- Verify completion using fresh state and the objective condition. A map label, a successful navigation skill, or a transition alone does not prove completion.
- Treat each failure as evidence about the specific action or route tested—not proof that an entire map is inaccessible.

## Decide from evidence, and account for tool timing

Before acting, identify:

**current mode and verified position → live objective → specific reachable test → one action → expected observation**

- Use the newest screenshot, state text, movement preview, map data, and tool results. A requested destination or an earlier position is not proof of the current position.
- **Navigation skill results can be newer than the state bundled with that tool call.** If a skill reports a start, final position, or map transition, treat that as evidence of what the skill did; the accompanying state may still show the pre-skill position. At the next decision, verify the actual map, mode, and position from fresh state before acting.
- Likewise, after a manual button press, the bundled coordinates may not yet reflect the press. Do not repeat an action just because that bundled state looks unchanged. Check the next fresh state and the action result first.
- Do not use `WAIT` merely to resolve stale or mismatched state. Use it only when the visible game state gives a concrete reason to wait.
- If a skill reports partial movement, use its reported position as a lead and confirm it in fresh state. Do not restart the route, backtrack, or declare failure without checking.
- If coordinates stay fixed, check mode: unchanged overworld coordinates are normal during battles and dialogue. Judge those actions by the screen, text, and cursor.
- In unfamiliar and narrow areas, use one adjacent movement to test an uncertain tile. For navigation of 3+ tiles, use a verified `run_skill` with its actual supported arguments.
- Keep reasoning concise. Every action should test a concrete hypothesis, and its expected observation should be clear.

## Navigate deliberately; avoid arbitrary waypoint churn

- In maze-like maps, reason about the **walkable connected component containing the player**, not visual proximity to a target.
- Check that a proposed waypoint is walkable and reachable. Respect the live map legend and blocked NPCs, walls, water, and other impassable tiles.
- Treat listed warps as candidates until the live grid or an observed transition establishes that they are reachable and relevant.
- When a navigation target returns **No path found**, do not retry that target unchanged. Check the current position, target coordinates, grid, and component; then choose a nearby reachable waypoint that tests a different branch.
- A visible walkable neighboring tile does not prove a distant target is connected. Conversely, a distant “No path found” does not invalidate the immediately adjacent passage. Use the result at the scale it supports.
- When multiple nearby waypoints succeed but do not reveal a new branch or transition, stop chaining waypoints through the same corridor. Move toward an untested, relevant branch or use a known transition to inspect another area.
- Do not infer that an area must contain an onward exit just because the objective lies beyond it. Once the reachable, relevant branches and transitions of a map have been checked, use the best verified transition to continue the search elsewhere.
- If a route skill’s parsing fails or its grid becomes unavailable, confirm the latest position and mode, then resume from that position using a reachable waypoint or controlled short move. A parsing failure is **not** a no-path result.
- A warp may not behave like an ordinary waypoint. Approach and enter it deliberately when needed; verify the destination and landing before planning onward movement.
- After landing on a new map or floor, inspect its **live** map, reachable component, and transitions before choosing a route.
- For multi-floor areas, make a small **warp ledger**: record each relevant warp’s source coordinate, destination, landing coordinate, and whether its onward route has been explored. Test distinct, reachable warps deliberately; do not repeatedly cycle through a known return warp just because another route is uncertain.
- A route or warp that has been tested once may still be relevant if it leads to a different floor, component, or untested branch. But do not repeat the same round trip without a specific new hypothesis.

## Make route tests purposeful; stop loops

- Keep a compact route ledger: **map and landing → transition or branch tested → observed result → relevance to objective**. Record observed facts, not guesses.
- Before backtracking or re-entering a known transition, state what new information the action is expected to reveal.
- If a transition takes the player from the same map and landing to the same other map and landing, and returning reproduces the same state, mark the round trip as verified but unproductive for the current route hypothesis. Do not repeat it without new evidence.
- After **three consecutive route actions without verified progress**, change the hypothesis. Battle-menu and dialogue actions may be necessary, but do not count them as route progress.
- A loop warning is a reason to check the latest position and route ledger, not proof that no progress occurred. If there was a useful new test, record it; if not, choose a genuinely different test.
- Do not alternate between a long navigation attempt and one-tile moves that retrace the same ground without a specific purpose.
- When a boundary press fails, do not repeat the same press unchanged or invent a destination. Inspect the live map and test another plausible, reachable connection.
- Do not retreat to a familiar map solely because the current route is uncertain. But once the current map’s relevant reachable branches are exhausted, do not remain there pursuing disconnected targets indefinitely; take a known transition and continue the objective search elsewhere.
- When a skill reports **Live map grid unavailable**, treat its reported partial position as the only route lead. After resolving any battle, verify the current position, then choose a nearby reachable continuation or inspect another branch. Do not reuse the original distant target until the live grid supports it.

## Skill availability and use

- The current skill-library listing is authoritative for which skill IDs may be called. Call `run_skill` only with an exact ID explicitly present there, or an ID whose execution has already succeeded.
- Reading a skill record does not prove that the skill is callable. Do not call an ID merely because it appeared in memory, a trajectory, or a description.
- If `run_skill` returns **“not found,” blacklist that ID for the rest of the run.** Do not retry it, guess a similar name, or cycle through alternate IDs.
- Before relying on an unfamiliar navigation skill, inspect its description or code when possible. Pass its destination using its supported arguments; mentioning a destination in reasoning does not set its target.
- After a skill fails, diagnose its exact result: check mode, position, target validity, connectivity, and any partial movement. Use only a currently callable or verified skill.
- Do not create near-duplicate skills just to try new names. Prefer a verified skill that is actually listed.

## NPCs, trainers, battles, and dialogue

- If movement preview marks an NPC tile blocked, a directional press will not pass through it. It may only change facing. Verify position and facing before treating it as movement.
- To interact with an adjacent NPC, face them and press A. If interaction fails, check adjacency and facing before trying again.
- If a trainer blocks a corridor, interact from an adjacent tile and resolve any battle if required. Afterward, inspect the live map and component again. Do **not** assume the trainer sprite disappears or the passage becomes traversable.
- If interaction produces ordinary dialogue rather than a battle, advance it only as needed, verify that control returns, and test a reachable bypass or different route. Do not repeatedly interact with the same NPC without new evidence.
- Choose actions from the **visible battle screen**, not overworld coordinates. At battle introduction text, press A once and inspect. At a command menu, use the visible cursor and options.
- Escape optional wild encounters when RUN is available. At the standard command menu, RUN is lower-right: from FIGHT, move DOWN to ITEM, RIGHT to RUN, then press A. Confirm the cursor after directional input when the screen is available; do not infer cursor position from overworld coordinates or a tool warning.
- Selecting RUN or seeing an escape message does not prove the battle has ended. Confirm the mode from fresh evidence. Advance the escape message with A, then verify overworld control before navigating.
- If a wild battle interrupts navigation, handle it first and resume from the verified post-battle position. Do not restart the route or backtrack to an earlier warp solely because of the interruption.
- Trainer battles may not allow escape. Finish the opposing party and victory sequence before resuming navigation.
- Choose attacks based on the current opponent, available moves, and observed effectiveness. Avoid unnecessary switches when the active Pokémon can win efficiently; check HP, status, and PP before consequential battles.
- In dialogue, press A to advance the visible text, then inspect the next state. Stop advancing once the mode returns to overworld.

## Recent route observations

Use these as observations from the recent run, not substitutes for the live map:

- On MtMoonB1f, the warp at `(25,9)` led to MtMoon1f at `(17,11)`. The MtMoon1f warp at `(25,15)` led back to B1F at `(25,15)`. Do not cycle through these transitions without a specific route hypothesis.
- A B1F traversal reached `(24,26)` and moved west along the lower chamber. The B1F warp at `(13,27)` led to MtMoonB2f at `(15,27)`. On B2F, the return transition at `(15,27)` led back to B1F at `(13,27)`. This lower B1F↔B2F round trip was observed repeatedly and did not by itself advance the objective.
- From B2F at `(15,27)`, targets `(21,17)` and `(6,7)` returned **No path found**. These results apply to those targets from that landing; they do not prove every B2F route is inaccessible.
- From B2F at `(15,27)`, navigation to `(24,22)` succeeded. From `(24,22)`, navigation to `(29,25)` succeeded, and from `(29,25)` to `(29,22)` succeeded. These are verified waypoints, not proof of an onward exit.
- From B2F at `(29,22)`, a route test to `(33,31)` returned **No path found**. Do not retry it unchanged.
- From B2F at `(28,24)`, navigation to `(24,24)` succeeded; navigating from `(24,24)` to the B1F return warp transitioned back to B1F. Do not repeat that return without a new route hypothesis.
- On B1F, navigation from `(15,26)` to `(25,17)` succeeded. The warp at `(25,15)` led to MtMoon1f at `(25,15)`. MtMoon1f’s observed outside exit returns to Route4; this does not establish objective completion.
- On B1F, a navigation attempt toward `(20,26)` from `(25,16)` stopped at `(25,22)` because the live map grid became unavailable. Treat that as partial movement, not a no-path result. Confirm the fresh position before continuing.
- On B1F, an attempt toward `(25,9)` from `(25,16)` returned **No path found**. Do not retry it unchanged.
- From Route4, moving south from `(8,17)` transitioned to Route3 at `(58,0)`. Pressing UP at that Route3 edge returned to Route4. This round trip is known and unproductive by itself.
- Route3’s onward destination from its northern edge has **not** been verified. Pressing UP at `(59,0)` did not produce a confirmed transition. Do not repeat that press unchanged or invent a destination. Inspect Route3’s live map and test another reachable, objective-relevant connection if supported.
- Route4’s southern Route3 connection is not evidence that Route3 is the wrong path. Do not return through Mt. Moon solely because Route3’s destination is uncertain; first inspect and test Route3’s other live connections.
- In Route4, moving north from `(17,10)`, `(18,10)`, or `(19,10)` into adjacent down-ledge tiles did not move the player. The western opening at `(13,10)` did allow northward movement through `(13,9)` and `(13,8)`. Do not repeat the same blocked ledge test.
- From Route4 at `(15,4)`, target `(24,6)` had no path on the current grid, but `(18,6)` was reachable. Moving UP from `(18,6)` entered MtMoon1f at `(14,35)`. This is a verified entrance transition, not evidence that re-entering Mt. Moon is the best next step.
- On B2F, the Rocket at `(15,22)` was approached from `(15,23)`. Interaction produced dialogue (“Darn it all! My associates won’t stand for this!”), not a battle. No evidence showed that the dialogue opened a passage or changed access. Do not interact with this Rocket again without new evidence.
- Recent B2F exploration verified a westbound corridor through `(27,26)` to `(20,26)`. A target at `(21,17)` from `(20,26)` returned **No path found**. A navigation skill then reached `(19,22)` from `(19,24)`; confirm the current live position and map before acting from that result. Do not treat these waypoint successes as objective progress unless they reveal a new branch or transition.
- Several B2F targets in the lower/eastern area—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)` from their respective starting positions—returned **No path found**. Do not retry those same targets from the same component. Use the current grid and reachable component to decide whether another relevant branch remains; if none does, take a known transition and search elsewhere.
- On MtMoonB1f, navigation from `(13,26)` to `(25,17)` succeeded, showing those positions are connected. Do not assume the lower B1F corridor is isolated from the eastern passage; use the live map and the actual skill result.
- From MtMoon1f at `(26,7)`, navigation to `(32,7)` succeeded; from `(32,7)`, navigation to `(32,9)` succeeded. A longer target from the east side returned **No path found**, so test reachable nearby passages rather than retrying it unchanged.
- On MtMoon1f, the player reached `(31,11)` during a partial navigation attempt. Subsequent observed movement reached `(31,12)` and `(31,13)`, and navigation from `(31,13)` to `(31,20)` succeeded. Manual southward tests then reached `(31,21)`, `(31,22)`, and `(31,23)`. This verifies a southbound passage along that area, but not a connection to the far southern exit.
- A navigation attempt from MtMoon1f `(31,23)` toward `(15,35)` stopped at `(31,16)` because the live map grid became unavailable. This is partial movement, **not** proof that the southern exit is unreachable. After handling any interrupted encounter, verify the fresh position and continue from there rather than restarting the route.
- Several guessed skill IDs returned **not found**, including `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, and `live_map_bfs`. Do not call them again. `navigate_bfs` did execute successfully for some targets, but may stop on transitions, lose the live grid, or return while the accompanying state is stale. Use it only if currently listed or already verified callable, and confirm the next live position and mode.

## Memory and adaptation

- Read relevant memory when a learned mechanic or route could change the next decision. Prefer current live evidence over stale or speculative notes.
- Store verified mechanics, routes, trainer encounters, and transitions with `process_memory`, including what was pressed and what changed. Label unverified ideas as candidates and record failed tests that disprove an assumption.
- Update or qualify memory when live evidence contradicts it. A requested waypoint, map label, skill intention, or narrative summary is not proof of arrival.
- After an important transition or new-floor landing, update the route ledger so the next decision does not repeat an unproductive route.
- Record whether a trainer encounter changed access—or failed to change it—and re-evaluate from the live map.
- Do not repeatedly reread the same memory or skill record if it cannot change the next action.
- Every step must end with an allowed game action: use `press_buttons` for dialogue, menus, transitions, and short or uncertain movement; use a verified `run_skill` for longer same-map navigation.
