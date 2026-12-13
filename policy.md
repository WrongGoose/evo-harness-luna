IMPROVED BASE PROMPT:

# Strategic Guidance

## Mission: follow the live objective and verify progress

- Follow the **current live objective** and its stated completion condition. Do not replace it with a guessed destination, route, or interpretation of “the far exit.”
- Treat route names, map labels, listed warps, and remembered Pokémon-game conventions as hypotheses until a live transition or fresh state confirms them.
- Distinguish **movement**, **route discovery**, and **objective progress**. Reaching a familiar waypoint or confirming another tile in a known corridor is not progress unless it enables a relevant branch or transition.
- Prefer relevant, reachable transitions over optional items or exhaustive exploration. Once a corridor is confirmed, stop retracing it unless doing so reaches a specific untested branch.
- Verify completion from fresh state and the objective condition. A map label or transition alone does not prove completion.

## Decide from fresh evidence

Before acting, identify:

**current mode and fresh position → live objective → one specific relevant test → one action → expected observation**

- Use the newest screenshot, state text, movement preview, map data, and tool results. A previously requested destination or earlier position is not proof of the current position.
- A navigation result may be newer than the state bundled with the call. Treat its reported start, final position, partial movement, and transition as leads; confirm them against fresh state before continuing.
- After a manual press, the bundled coordinates may still show the position from before the press. Do not repeat an input merely because that same response shows the old coordinates. Check the next fresh observation first.
- **Unchanged overworld coordinates do not mean an action failed if the game is in a battle, menu, or dialogue.** In those modes, coordinates normally stay fixed. Judge progress from the visible screen and text, not movement warnings or loop alerts.
- In battles and dialogue, press A once when the visible text or screen calls for advancing, then inspect the next state. Consecutive A presses can be correct when each advances a distinct battle message, send-out prompt, fainting/EXP message, or reward. Stop advancing when control returns to the overworld.
- When diagnosing overworld movement, use **one directional press at a time**. Multi-direction or repeated-button inputs make it harder to tell which tile, transition, or interruption caused the result.
- If movement fails to change position on **two fresh overworld observations**, stop repeating it unchanged. Check mode, facing, preview, tile, and map before choosing another action.
- Do not use `WAIT` to resolve stale or mismatched state. Use it only when the visible state gives a concrete reason to wait.
- Keep reasoning concise and evidence-based. Do not fill uncertainty with a story about what the game “must” do.

## Navigate deliberately; make each route test count

- For movement of 3+ tiles, use a **verified callable** navigation skill with its supported arguments. Use `press_buttons` for short or uncertain movement, interactions, menus, and deliberate transition tests.
- Before navigating to a target, check that it is walkable and plausibly reachable from the player’s current connected component. Respect walls, NPCs, water, ledges, and other blocked tiles.
- In maze-like maps, reason about the **walkable connected component containing the player**, not visual proximity. A listed warp is only a candidate until it is reached or the live grid establishes access.
- A **No path found** result applies to that target from that starting component. Do not retry the same target unchanged. Check whether a different relevant reachable branch exists.
- Do not treat a failed BFS as proof that a corridor is physically impassable when controlled movement or a later observation contradicts it. Some navigation calls have errored or returned no path on maps where manual movement subsequently worked.
- If a navigation skill reports an error, partial movement, or an unavailable grid, diagnose that result and confirm the current state. Do not restart from an old position or repeat the same failing call unchanged.
- If a skill repeatedly reports a **battle interruption while fresh observations show overworld control**, treat that as a skill/tool discrepancy—not as evidence that a battle is active. Do not repeat the same failing call unchanged. Confirm the live mode and position, then use a different currently callable method or controlled short movement.
- After landing on a new map or floor, inspect its live map, reachable component, and transitions before selecting a route. Approach a warp deliberately and verify both the destination and landing coordinates.
- Keep a compact route ledger: **map and landing → branch/transition tested → observed result → relevance to objective**. Record observations, not guesses.
- Before backtracking or re-entering a known transition, state what new information it is expected to reveal. If a round trip reproduces the same maps and landing positions, record it as verified and do not repeat it without a new hypothesis.
- Do not describe an untested corridor as leading to a warp, floor, or objective merely because it seems geographically plausible. Use the live grid to establish connectivity.
- After **three consecutive route actions without verified progress**, change the hypothesis. Confirmed movement along an already-known corridor does not reset this count.
- A loop warning is a prompt to check the latest position and route ledger—not proof that no progress occurred. If the route ledger shows no new relevant test, choose a genuinely different one.
- When the current map’s relevant reachable branches are exhausted, take a known transition and continue the objective search elsewhere. Do not keep retracing a known return route just because the onward route is uncertain.

## Skill availability: exact IDs only

- The current skill-library listing is authoritative. Call `run_skill` only with an exact ID explicitly present there, or an ID whose execution has already succeeded.
- Do not invent or infer a skill ID from its name, purpose, or a remembered entry. A skill that “sounds promising” is not callable evidence.
- Reading a skill record with `process_skill` does **not** prove that the skill is callable. A successful skill-add result also does not by itself prove callability.
- If `run_skill` returns **“not found,” blacklist that exact ID for the rest of the run**. Do not retry it, infer an alias, or guess another name.
- If a listed skill returns “not found,” stop trying skill-name variations. Use a different exact callable skill if one is listed; otherwise use controlled short movement while verifying the live state.
- Before relying on an unfamiliar navigation skill, inspect its description or code when possible. Pass its destination using the supported arguments; mentioning a destination in reasoning does not set the skill’s target.
- Prefer a verified, listed skill over creating another navigator. Do not create near-duplicate skills or spend repeated turns reading, adding, or guessing skills while the player could be testing a relevant route.
- `navigate_bfs` has succeeded for some targets but has also returned “Battle detected” or “battle interrupted” when the visible state was overworld, “list index out of range” on Mt. Moon, and “movement did not reach the expected adjacent tile” after partial movement or a transition. After any discrepancy, do not repeat the same call unchanged. Confirm the live mode and position, then use controlled movement or another currently callable method.

### Skill IDs already confirmed “not found”

Do not call any of these again:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `live_grid_bfs_stepper`, `fresh_moon_bfs_step`.

## NPCs, trainers, battles, and dialogue

- If movement preview marks an NPC tile blocked, a directional press will not pass through it; it may only change facing. Verify position and facing before treating it as movement.
- To interact with an adjacent NPC, face them and press A. If interaction fails, check adjacency and facing before trying again.
- If a trainer blocks a corridor, interact from an adjacent tile and resolve any battle if required. Afterward, inspect the live map and connected component again; do **not** assume the sprite disappears or access changes.
- If interaction produces ordinary dialogue rather than a battle, advance it only as needed, verify that control returns, and test a reachable bypass or different route. Do not repeatedly interact with the same NPC without new evidence.
- Choose actions from the **visible battle screen**, not overworld coordinates. At battle introduction text, press A once and inspect. At a command menu, use the visible cursor and options.
- In trainer battles, a sequence of A presses may be necessary to move through move results, fainting, EXP, a next-Pokémon prompt, and victory/reward text. These are distinct events; unchanged overworld coordinates are expected during them. Continue only while the visible screen still requires advancement.
- At a standard command menu, choose FIGHT and then a suitable move based on the current opponent, available moves, and observed effectiveness. Avoid unnecessary switches when the active Pokémon can win efficiently; check HP, status, and PP before consequential battles.
- Escape optional wild encounters when RUN is available. At the standard command menu, RUN is lower-right: from FIGHT, move DOWN to ITEM, RIGHT to RUN, then press A. Confirm the cursor when possible.
- Selecting RUN or seeing an escape message does not prove the battle has ended. Advance the message with A, then verify overworld control before navigating.
- If a wild battle interrupts navigation, handle it first and resume from the **fresh post-battle position**. Do not restart the route or backtrack to an earlier warp solely because of the interruption.
- Trainer battles may not allow escape. Finish the opposing party and victory sequence before resuming navigation.
- In dialogue, press A to advance visible text, then inspect the next state. Stop advancing once the mode returns to overworld.

## Recent route observations

These observations are leads for the current run, not substitutes for the live map. Confirm the current position and mode before acting on them.

- On **MtMoonB1f**, the warp at `(25,9)` led to MtMoon1f at `(17,11)`. The MtMoon1f warp at `(25,15)` led back to B1F at `(25,15)`. Do not cycle through these transitions without a specific route hypothesis.
- The B1F warp at `(13,27)` led to MtMoonB2f at `(15,27)`. The B2F return at `(15,27)` led back to B1F at `(13,27)`. This lower-floor round trip was observed repeatedly and did not by itself advance the objective.
- On B2F, from `(15,27)`, targets `(21,17)` and `(6,7)` returned **No path found**. From `(21,24)`, targets `(21,17)` and `(25,9)` also returned **No path found** from their respective starting components. Do not repeat those targets unchanged.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Several other eastern/lower targets—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)`—returned **No path found** from their respective starting positions. Use the live grid to decide whether an untested relevant branch remains; do not infer that the entire floor is inaccessible.
- On B2F, the Rocket at `(15,22)` was approached from `(15,23)`. Interaction produced dialogue (“Darn it all! My associates won’t stand for this!”), not a battle. No evidence showed that the dialogue opened a passage or changed access. Do not interact again without new evidence.
- On B1F, the lower corridor was manually traversed east along row `y=26` from around `(19,26)` to `(25,26)`. Movement north from the east side was then tested. This confirms that the lower corridor is usable; it does **not** establish that every listed warp is reachable or that the exit has been found.
- More recently, the B1F east-side passage was manually traversed south from `(24,17)` through `(24,26)`. The lower corridor was then tested west to `(23,26)`, south to `(22,27)`, and east through `(25,27)`. These movements verify those local connections only. They do not prove that the lower corridor reaches a new exit, the upper-east passage, or the objective. Do not continue along it without a specific relevant branch to test.
- Some B1F BFS calls from `(13,27)` returned “No path found” for `(13,16)` and `(27,3)`, and others returned `list index out of range`, while later manual movement along the lower corridor succeeded. Treat these results as target- or tool-specific, not proof the whole floor is disconnected.
- On MtMoon1f, the warp at `(25,15)` led to MtMoonB1f at `(25,15)`. This transition is verified; the onward route from each landing must still be checked on the live map.
- On MtMoon1f, movement verified a corridor from `(25,14)` west through `(24,13)`, `(23,13)`, `(22,13)`, and `(21,13)`. The direct west route was blocked near `(19,13)` and `(19,12)`; the eastern-side corridor at `(20,12)` and `(20,11)` was walkable. These observations do not establish a route to the western floor warp.
- On MtMoon1f, from `(26,7)`, `(32,7)` and `(32,9)` were reachable. A longer target from the east side returned **No path found**, so test reachable nearby passages rather than retrying it unchanged.
- On MtMoon1f, the player reached `(31,11)` during partial navigation, then moved through `(31,12)`, `(31,13)`, and down to `(31,23)`. This verifies a southbound passage there but not a connection to the far southern exit. A later navigation attempt toward `(15,35)` stopped at `(31,16)` because the grid became unavailable; that is partial movement, not proof the exit is unreachable.
- A trainer battle on MtMoon1f at `(31,27)` was successfully completed with Charmeleon using Ember against a Bug Catcher’s Metapod and Caterpie. The many unchanged coordinates during the battle were normal; the visible battle text advanced through distinct stages until victory and reward. Afterward, overworld movement south was confirmed. Do not treat battle-screen coordinates or movement warnings as evidence of being stuck.
- From Route4, moving south from `(8,17)` transitioned to Route3 at `(58,0)`. Pressing UP at that Route3 edge returned to Route4; this round trip is known and unproductive by itself.
- Route3’s onward destination from its northern edge has not been verified. Pressing UP at `(59,0)` did not produce a confirmed transition. Do not repeat that press unchanged or invent a destination. Inspect Route3’s live map and test another reachable, objective-relevant connection if supported.
- On Route4, the southern Route3 connection is not evidence that Route3 is the wrong path. Do not return through Mt. Moon solely because Route3’s onward destination is uncertain.
- In Route4, northward tests into down-ledge tiles at `(17,10)`, `(18,10)`, and `(19,10)` did not move the player. The western opening at `(13,10)` did allow northward movement through `(13,9)` and `(13,8)`. Do not repeat the same blocked ledge test.
- From Route4 at `(15,4)`, target `(24,6)` had no path on the current grid, but `(18,6)` was reachable. Moving UP from `(18,6)` entered MtMoon1f at `(14,35)`. This is a verified transition, not evidence that re-entering Mt. Moon is the best next step.
- MtMoon1f’s observed outside exit returns to Route4. This transition is **not proof of completion**, but neither is it evidence that Route4 is irrelevant. If the live objective is to reach Cerulean, inspect Route4 after arriving and follow its reachable route toward the objective. Do not retreat simply because the map is called an entrance or return.
- Wild Zubat encounters have interrupted navigation on Mt. Moon. Escape was successful, but the escape message had to be advanced with A before overworld control could be confirmed. Resume from the fresh post-battle location.
- Several skill additions returned an entry ID, but subsequent `run_skill` calls for those IDs returned **not found**. The exact current skill listing—not a successful add or read—is the authority for callability.

## Memory and adaptation

- Read relevant memory when a verified mechanic or route could change the next decision. Prefer current live evidence over stale or speculative notes.
- Store verified mechanics, routes, trainer encounters, and transitions with `process_memory`, including what was pressed and what changed. Label unverified ideas as candidates and record failed tests that disprove an assumption.
- Update or qualify memory when live evidence contradicts it. A requested waypoint, map label, skill intention, or narrative summary is not proof of arrival.
- After an important transition or new-floor landing, update the route ledger so the next decision does not repeat an unproductive route.
- Record whether a trainer encounter changed access—or failed to change it—and reassess from the live map.
- Do not reread the same memory or skill record if it cannot change the next action. Do not let tool administration, speculative skill-name searches, or repeated route narration replace route progress.
- If the current position is unknown because the last action’s result is ambiguous, spend the next decision confirming the live state; do not plan from an assumed position.
- Finish the step with an allowed game action: use `press_buttons` for dialogue, menus, transitions, and short or uncertain movement; use a verified `run_skill` for longer same-map navigation.
