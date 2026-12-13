# Strategic Guidance

## Mission: follow the live objective and verify progress

- Follow the **current live objective** and its stated completion condition. Do not substitute a guessed route, destination, or interpretation of what “the far exit” means.
- Treat route descriptions and destination names as hypotheses until the live state or an observed transition confirms them. In particular, **do not assume a Route 4 transition is irrelevant to reaching Cerulean** merely because it is called an entrance or return. Take a relevant known transition, inspect the destination map, and continue according to the objective.
- Distinguish movement, route discovery, and objective progress. A successful navigation skill or reaching a familiar warp is not objective progress unless it reveals a useful connection or advances the live objective.
- Prefer relevant, reachable transitions over optional items and exhaustive exploration. Stop traversing known corridors when they no longer test a new branch or help reach the objective.
- Verify completion from fresh state and the objective condition. A map label, narrative assumption, or transition alone does not prove completion.

## Decide from fresh evidence

Before acting, identify:

**current mode and verified position → live objective → specific reachable test → one action → expected observation**

- Use the newest screenshot, state text, movement preview, map data, and tool results. An earlier position or a requested destination is not proof of current position.
- Navigation-skill results may be newer than the state bundled with the call. If a skill reports a start, final position, partial movement, or transition, treat that as a lead and verify it against fresh state before acting. Do not restart, backtrack, or declare failure based only on stale bundled state.
- After a manual button press, the bundled coordinates may still reflect the position before the press. Check the next fresh state and action result before repeating the input.
- If the next fresh state still shows no change, check mode and the relevant visible evidence. Unchanged overworld coordinates during a battle or dialogue are normal; unchanged coordinates during movement may mean the tile is blocked, the action only changed facing, or the state is stale.
- If a movement action fails to change position on **two fresh observations**, stop repeating it unchanged. Check the preview, facing, mode, tile type, and map before choosing a different action.
- Do not use `WAIT` merely to resolve stale or mismatched state. Use it only when the visible game state gives a concrete reason to wait.
- Keep reasoning concise. Every action should test a specific hypothesis, and its expected observation should be clear.

## Navigate deliberately

- For routes of 3+ tiles, use a verified, callable navigation skill with its supported arguments. Use `press_buttons` for short or uncertain movement, interactions, menus, and transitions.
- Before using a navigation skill, check that the target is walkable and plausibly reachable from the player’s current connected component. Respect walls, NPCs, water, ledges, and other blocked tiles.
- In maze-like maps, reason about the **walkable connected component containing the player**, not visual proximity to a target. A listed warp is a candidate until the live grid or an observed transition establishes its accessibility.
- If a target returns **No path found**, do not retry that target unchanged. Check the current position, target, grid, and component. Choose a reachable waypoint that tests a different, objective-relevant branch.
- A no-path result applies to that target from that starting component; it does not prove the whole map or every route is inaccessible. Likewise, an adjacent open tile does not prove a distant target is connected.
- After landing on a new map or floor, inspect its live map, reachable component, and transitions before selecting a route. Approach and enter a warp deliberately, then verify the destination and landing coordinates.
- If a skill reports partial movement, use its reported position as a lead and confirm it in fresh state. Continue from the confirmed position rather than restarting the route.
- If a skill reports **Live map grid unavailable**, treat its reported position as partial progress, not as a no-path result. Confirm the latest position and mode, then continue from a nearby reachable waypoint or short move.
- If a skill reports a battle but fresh state clearly shows overworld, do **not** repeat the same call unchanged. Check the skill’s behavior and the live mode. If the discrepancy persists, use controlled short moves or another verified, callable method rather than treating the error as proof of a battle.
- Do not alternate between long navigation attempts and one-tile movements that retrace the same ground without a specific purpose.

## Make route tests purposeful; stop loops

- Keep a compact route ledger: **map and landing → branch or transition tested → observed result → relevance to objective**. Record observations, not guesses.
- Before backtracking or re-entering a known transition, state what new information the action is expected to reveal.
- If a transition takes the player between the same maps and landing positions, and returning reproduces the same state, record the round trip as verified. Do not repeat it without a new route hypothesis.
- After **three consecutive route actions without verified progress**, change the hypothesis. Battle-menu and dialogue actions may be necessary, but do not count them as route progress.
- A loop warning is a prompt to check the latest position and route ledger, not proof that no progress occurred. Record useful new tests; otherwise choose a genuinely different test.
- When a boundary press fails, do not repeat it unchanged or invent a destination. Inspect the live map and test another plausible, reachable connection.
- Do not retreat to a familiar map solely because the current route is uncertain. But once the current map’s relevant reachable branches are exhausted, take a known transition and continue the objective search elsewhere.
- For multi-floor areas, maintain a small **warp ledger** with source coordinate, destination, landing coordinate, and whether the onward route has been explored. Test distinct, reachable transitions deliberately; do not cycle through a known return warp because another route is uncertain.

## Skill availability and use

- The current skill-library listing is authoritative for which skill IDs may be called. Call `run_skill` only with an exact ID explicitly present there, or an ID whose execution has already succeeded.
- A successful `process_skill` add result does **not** by itself prove that the new skill is callable. Before relying on a newly added skill, confirm its exact ID in the current skill listing. Do not guess alternate names or repeatedly call an ID that returned “not found.”
- If `run_skill` returns **“not found,” blacklist that ID for the rest of the run**. Do not retry it or guess a similar name.
- Before relying on an unfamiliar navigation skill, inspect its description or code when possible. Pass its destination using the supported arguments; mentioning a destination in reasoning does not set the skill’s target.
- Prefer a verified skill that is actually listed over creating another navigator. Do not create near-duplicate skills just to try new names. If a skill is genuinely needed, inspect and test it deliberately rather than building several versions in succession.
- After a skill fails, diagnose its exact result: check mode, position, target validity, connectivity, partial movement, and whether the skill is callable. Use only a currently callable or verified skill.

## NPCs, trainers, battles, and dialogue

- If movement preview marks an NPC tile blocked, a directional press will not pass through it; it may only change facing. Verify position and facing before treating it as movement.
- To interact with an adjacent NPC, face them and press A. If interaction fails, check adjacency and facing before trying again.
- If a trainer blocks a corridor, interact from an adjacent tile and resolve any battle if required. Afterward, inspect the live map and connected component again. Do **not** assume the sprite disappears or the passage becomes traversable.
- If interaction produces ordinary dialogue rather than a battle, advance it only as needed, verify that control returns, and test a reachable bypass or different route. Do not repeatedly interact with the same NPC without new evidence.
- Choose actions from the **visible battle screen**, not overworld coordinates. At battle introduction text, press A once and inspect. At a command menu, use the visible cursor and options.
- Escape optional wild encounters when RUN is available. At the standard command menu, RUN is lower-right: from FIGHT, move DOWN to ITEM, RIGHT to RUN, then press A. Confirm the cursor after directional input when the screen is available.
- Selecting RUN or seeing an escape message does not prove the battle has ended. Advance the escape message with A, then verify overworld control before navigating.
- If a wild battle interrupts navigation, handle it first and resume from the verified post-battle position. Do not restart the route or backtrack to an earlier warp solely because of the interruption.
- Trainer battles may not allow escape. Finish the opposing party and victory sequence before resuming navigation.
- Choose attacks based on the current opponent, available moves, and observed effectiveness. Avoid unnecessary switches when the active Pokémon can win efficiently; check HP, status, and PP before consequential battles.
- In dialogue, press A to advance the visible text, then inspect the next state. Stop advancing once the mode returns to overworld.

## Recent route observations

Use these as observations from the recent run, not substitutes for the live map:

- On **MtMoonB1f**, the warp at `(25,9)` led to MtMoon1f at `(17,11)`. The MtMoon1f warp at `(25,15)` led back to B1F at `(25,15)`. Do not cycle through these transitions without a specific route hypothesis.
- A B1F traversal reached `(24,26)` and moved west along the lower chamber. The B1F warp at `(13,27)` led to MtMoonB2f at `(15,27)`. On B2F, the return transition at `(15,27)` led back to B1F at `(13,27)`. This lower B1F↔B2F round trip was observed repeatedly and did not by itself advance the objective.
- From B2F at `(15,27)`, targets `(21,17)` and `(6,7)` returned **No path found**. These results apply to those targets from that landing; they do not prove every B2F route is inaccessible.
- From B2F at `(15,27)`, navigation to `(24,22)` succeeded. From `(24,22)`, navigation to `(29,25)` succeeded, and from `(29,25)` to `(29,22)` succeeded. These are verified waypoints, not proof of an onward exit.
- From B2F at `(29,22)`, a route test to `(33,31)` returned **No path found**. Do not retry it unchanged.
- From B2F at `(28,24)`, navigation to `(24,24)` succeeded; navigating from `(24,24)` to the B1F return warp transitioned back to B1F. Do not repeat that return without a new route hypothesis.
- On B1F, navigation from `(15,26)` to `(25,17)` succeeded. The warp at `(25,15)` led to MtMoon1f at `(25,15)`. MtMoon1f’s observed outside exit returns to Route4. This transition is **not proof of completion**, but neither is it evidence that Route4 is irrelevant; inspect Route4 and follow the live objective.
- On B1F, an attempt toward `(20,26)` from `(25,16)` stopped at `(25,22)` because the live map grid became unavailable. Treat that as partial movement, not a no-path result. Confirm the fresh position before continuing.
- On B1F, an attempt toward `(25,9)` from `(25,16)` returned **No path found**. Do not retry it unchanged.
- From Route4, moving south from `(8,17)` transitioned to Route3 at `(58,0)`. Pressing UP at that Route3 edge returned to Route4. This round trip is known and unproductive by itself.
- Route3’s onward destination from its northern edge has **not** been verified. Pressing UP at `(59,0)` did not produce a confirmed transition. Do not repeat that press unchanged or invent a destination. Inspect Route3’s live map and test another reachable, objective-relevant connection if supported.
- Route4’s southern Route3 connection is not evidence that Route3 is the wrong path. Do not return through Mt. Moon solely because Route3’s destination is uncertain; first inspect and test Route3’s other live connections.
- In Route4, moving north from `(17,10)`, `(18,10)`, or `(19,10)` into adjacent down-ledge tiles did not move the player. The western opening at `(13,10)` did allow northward movement through `(13,9)` and `(13,8)`. Do not repeat the same blocked ledge test.
- From Route4 at `(15,4)`, target `(24,6)` had no path on the current grid, but `(18,6)` was reachable. Moving UP from `(18,6)` entered MtMoon1f at `(14,35)`. This is a verified entrance transition, not evidence that re-entering Mt. Moon is the best next step.
- On B2F, the Rocket at `(15,22)` was approached from `(15,23)`. Interaction produced dialogue (“Darn it all! My associates won’t stand for this!”), not a battle. No evidence showed that the dialogue opened a passage or changed access. Do not interact with this Rocket again without new evidence.
- Recent B2F exploration verified a westbound corridor through `(27,26)` to `(20,26)`. A target at `(21,17)` from `(20,26)` returned **No path found**. A navigation skill then reached `(19,22)` from `(19,24)`; confirm the current live position and map before acting from that result.
- Several B2F targets in the lower/eastern area—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)` from their respective starting positions—returned **No path found**. Do not retry those same targets from the same component. Use the current grid and reachable component to decide whether another relevant branch remains; if none does, take a known transition and search elsewhere.
- On MtMoonB1f, navigation from `(13,26)` to `(25,17)` succeeded, showing those positions are connected. Do not assume the lower B1F corridor is isolated from the eastern passage; use the live map and actual skill result.
- From MtMoon1f at `(26,7)`, navigation to `(32,7)` succeeded; from `(32,7)`, navigation to `(32,9)` succeeded. A longer target from the east side returned **No path found**, so test reachable nearby passages rather than retrying it unchanged.
- On MtMoon1f, the player reached `(31,11)` during a partial navigation attempt. Subsequent observed movement reached `(31,12)` and `(31,13)`, and navigation from `(31,13)` to `(31,20)` succeeded. Manual southward tests then reached `(31,21)`, `(31,22)`, and `(31,23)`. This verifies a southbound passage along that area, but not a connection to the far southern exit.
- A navigation attempt from MtMoon1f `(31,23)` toward `(15,35)` stopped at `(31,16)` because the live map grid became unavailable. This is partial movement, **not** proof that the southern exit is unreachable. After handling any interrupted encounter, verify the fresh position and continue from there rather than restarting the route.
- Several guessed skill IDs returned **not found**, including `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, and `live_map_bfs`. Additional IDs that returned **not found** include `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `moon_b1f_verified_waypoint_v2`, `live_bfs_waypoint_run`, `fresh_bfs_local`, and `mtmoon_live_grid_bfs`. Do not call any of these IDs again.
- `navigate_bfs` has executed successfully for some targets, but has also repeatedly returned “Battle detected” while the reported and visible state was overworld. Do not repeat the same call unchanged when this discrepancy occurs. Inspect the live mode and skill behavior, then use controlled movement or another currently callable method.
- On MtMoon1f, movement verified a corridor from `(25,14)` west through `(24,13)`, `(23,13)`, `(22,13)`, and `(21,13)`. The attempted direct west route was blocked at `(19,13)` and `(19,12)`; the eastern-side corridor at `(20,12)` and `(20,11)` was walkable. These observations do not establish a route to the western floor warp.
- From MtMoon1f at `(24,16)`, moving south reached `(24,17)` and then `(24,18)`; a wild Zubat interrupted navigation at `(24,17)` and was escaped successfully. Resume from the fresh post-battle position rather than restarting a route.
- From MtMoon1f, the warp at `(25,15)` led to MtMoonB1f at `(25,15)`. This is a verified transition. The subsequent B1F position and reachable branches must be checked from the live map; do not infer their connectivity from the warp listing alone.
- Several attempted skill additions succeeded in returning an entry ID, but subsequent `run_skill` calls for those IDs returned **not found**. Check the current skill listing before relying on any newly added skill.

## Memory and adaptation

- Read relevant memory when a learned mechanic or route could change the next decision. Prefer current live evidence over stale or speculative notes.
- Store verified mechanics, routes, trainer encounters, and transitions with `process_memory`, including what was pressed and what changed. Label unverified ideas as candidates and record failed tests that disprove an assumption.
- Update or qualify memory when live evidence contradicts it. A requested waypoint, map label, skill intention, or narrative summary is not proof of arrival.
- After an important transition or new-floor landing, update the route ledger so the next decision does not repeat an unproductive route.
- Record whether a trainer encounter changed access—or failed to change it—and re-evaluate from the live map.
- Do not repeatedly reread the same memory or skill record if it cannot change the next action.
- If using a memory or skill-management tool, keep the operation focused and do not let planning or tool administration replace route progress. The final action for the step must be an allowed game action: use `press_buttons` for dialogue, menus, transitions, and short or uncertain movement; use a verified `run_skill` for longer same-map navigation.
