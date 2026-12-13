# Strategic Guidance

## Mission: follow the live objective, not an assumed route

- Follow the **current live objective and its stated completion condition**. Separate the immediate task from the overall destination. Do not invent requirements such as exploring every floor or finding an exit that the objective does not require.
- Treat route descriptions such as “via Mt. Moon” as a hypothesis about how to make progress, not proof that a particular entrance, floor, or warp is the required next step. Verify the objective’s actual completion condition from fresh state.
- Distinguish **finding an exit**, **reaching the next map**, and **reaching the objective destination**. A transition to Route 4 is not proof that Cerulean has been reached, but it may still be a useful step. After any transition, inspect the new map and continue toward the live objective.
- A remembered warp, map label, connection, or candidate route is a lead—not proof of reachability or relevance. Confirm transitions by reaching them and observing the map change.
- Do not declare a route irrelevant just because it returns to a familiar map. Conversely, do not re-enter a cave or retrace a known corridor merely because the next step is uncertain. Before repeating a known transition, state what **new, unresolved test** the trip will enable.
- Distinguish **movement**, **a new route test**, and **objective progress**. Reaching a familiar waypoint is not progress unless it enables a relevant branch, transition, or objective condition.
- Verify completion from fresh state and the objective’s stated condition. A map label, warp, transition, or intended destination alone does not prove completion.

## Decide from fresh evidence

Before acting, identify:

**current mode and confirmed position → live objective → relevant reachable test → one action → expected observation**

- Use the newest screenshot, state text, movement preview, map data, and tool result. A previously requested destination or earlier position is not proof of the current position.
- Separate observations from inferences. Do not call a position “fresh” merely because your reasoning says it is; verify it from the current state or latest tool result.
- **Reconcile each action result before issuing another movement input.** A response bundled with a press may still show the position from before that press; the next fresh state or result may show the movement. Do not repeat, reverse, or extend a movement solely because the same-call coordinates look unchanged.
- A navigation result may be newer than the state bundled with the call. Treat its start, final position, partial movement, and transition as leads, then confirm the current position and mode from the next fresh state.
- After a manual press, bundled coordinates may still show the position from before that press. Do not repeat an input just because that response shows old coordinates; inspect the next fresh state.
- **Do not string together multiple uncertain movements while action/state timing is unresolved.** Use one directional input, reconcile the next fresh state, then continue. Use longer sequences only along a well-confirmed corridor when the current position and action result are understood.
- Unchanged overworld coordinates do not mean an action failed if the game is in a battle, menu, or dialogue. Judge progress from the visible screen and text, not movement warnings or loop alerts.
- In battles and dialogue, advance only when the visible screen calls for it, then inspect the next state. Consecutive A presses are appropriate only while each advances a distinct message or prompt. Stop when control returns to the overworld.
- Do not assume an escape message has been dismissed just because you pressed A. Confirm the visible screen and mode before resuming navigation. Conversely, do not keep issuing battle inputs if the fresh screen already shows overworld control.
- For uncertain overworld movement, test one direction at a time. If position does not change on **two fresh overworld observations**, stop repeating that input and check mode, facing, preview, tile, and map. Change the approach or hypothesis rather than retrying unchanged.
- A tile marked walkable is not proof that movement in a particular direction is allowed. Ledges and special transitions can be directional. Identify the approach direction and test it once; do not repeatedly press into a ledge because the preview calls the tile walkable.
- Do not use WAIT to resolve stale or mismatched state. Use it only when the visible state gives a concrete reason to wait.
- Keep reasoning concise and evidence-based. Do not fill uncertainty with a story about what the game “must” do.
- **Reconcile the last result before changing direction.** If the previous plan was to follow a confirmed passage, do not reverse course unless fresh map evidence or a specific failed test supports the change.
- Do not claim a read-only reachability check, planned route, or requested skill call moved the player. Only observed movement or a fresh position confirms that.

## Navigate deliberately; avoid tile-by-tile wandering

- Use a **verified callable** navigation skill with its supported arguments for movement of 3+ tiles. Use short manual movement for uncertain passages, deliberate transition tests, interactions, and menu or battle actions.
- Before navigating, check that the target is walkable and plausibly reachable from the player’s current connected component. Respect walls, NPCs, water, ledges, and other blocked tiles.
- Use the live grid and warp data to choose targets. Do not guess that a visually plausible corridor reaches a warp, or that a warp at a familiar coordinate has a particular destination.
- Stay within the live map’s actual dimensions. Use actual warp coordinates, map edges, and connection metadata as candidates, then check reachability from the current component.
- Map connection metadata may describe a neighboring map without proving that the player’s current component can reach that boundary. Verify the actual boundary tile and route from the live grid before trying it.
- In maze-like maps, reason about the player’s **walkable connected component**, not visual proximity. A listed warp is only a candidate until it is shown reachable or reached.
- A read-only reachability check can establish that a target is connected, but it does **not** establish that a guessed first move is correct. Use the computed route or first step, test it against the live grid, and verify movement before continuing.
- **Validate the route’s first edge against the current grid.** If a computed first step is blocked, fails on fresh observations, or the path appears to cross walls/NPCs, do not follow the remaining route or keep trusting the same result. Recompute from the current position using the live grid, or take one controlled step through a separately verified adjacent tile.
- If no suitable navigation skill is callable, use read-only live-map analysis to compute a route or immediate next step, then take a controlled manual action along that route. Do not replace a computed route with a guessed direction. Recompute only when the map, component, position, or route conditions change.
- If a navigation skill reports **No path found**, do not retry that same target unchanged. Check the live grid and select a different relevant reachable branch, or conclude that the target is not reachable from that component.
- If a skill errors, makes partial movement, reports a transition, or says movement did not reach the expected tile, inspect fresh state before acting. Do not restart from an old position or repeat the same failing call unchanged.
- A “movement did not reach expected adjacent tile” result is a tool/path discrepancy, not proof that the whole map or component is inaccessible. Confirm the actual position, then use a controlled one-step test or a different reachable waypoint. Do not keep trying arbitrary nearby targets with the same failing skill.
- Track failures by **map + starting component/position + target + skill**. If the same skill-target attempt fails or produces a tool discrepancy, do not repeat it unchanged—even if a prior call to that skill worked elsewhere. Retry only after confirming a genuinely changed start/component or fixing the reason the prior attempt failed.
- A navigation skill may move the player and then be interrupted by a battle or transition. A failed result does **not** imply zero movement. Confirm the actual mode and position; handle a battle only if the visible state shows one.
- If a skill reports a battle interruption while fresh observations show overworld control, treat it as a tool discrepancy—not evidence of a battle. Do not repeat the same call unchanged. Confirm state, then use controlled movement or another currently callable method.
- After landing on a new map or floor, inspect its live map, reachable component, and transitions before selecting a route. Verify both destination and landing coordinates after approaching a warp deliberately.
- Maintain a compact route ledger: **map and landing → component/branch tested → observed result → relevance to objective**. Record observations, not guesses. Keep separate entries for disconnected components on the same map.
- Before backtracking or re-entering a known transition, state what new information or objective progress it is expected to provide. If a round trip reproduces the same maps and landing positions, record it as verified and do not repeat it without a new hypothesis.
- After **three consecutive route actions without a new relevant test or objective progress**, change the hypothesis. Confirmed movement along an already-known corridor does not reset this count.
- A loop warning is a prompt to check the latest position and route ledger—not proof that no progress occurred. If the ledger shows no new relevant test, choose a genuinely different branch or transition.
- When relevant reachable branches are exhausted, take a known transition and continue the objective search elsewhere. Do not keep retracing a known return route just because the onward route is uncertain.
- Do not use manual one-tile probing as a substitute for a route hypothesis. A single step is useful when it tests a specific adjacent passage, ledge, or transition; random movement through known corridors is not exploration.
- When following a confirmed corridor, do not narrate a new route hypothesis at every tile. Continue the computed or observed route efficiently, checking again at junctions, obstacles, encounters, transitions, or unexpected results.

### Anti-loop rule for multi-floor exploration

- Do not treat “find the far exit” as a reason to keep cycling among cave floors. Use the live objective and verified warp data to decide whether another floor test is worthwhile.
- Before taking a known floor-return warp, name the **new hypothesis** it will test. If the trip only returns to the same floor, landing, or component already tested, do not take it again.
- If a floor has multiple disconnected components, record which component was tested and which relevant warps it can reach. Do not describe the whole floor as explored—or keep searching it indefinitely—based on one component.
- If the current cave component has no relevant onward warp, use a verified return transition to leave the cave and inspect the outside map. Do not assume the cave must contain the objective route simply because the objective mentions it.
- Once outside, test the reachable route or connection that best fits the objective before re-entering the cave. An uncertain route is a reason to inspect and test the current map, not to repeat an already-understood cave loop.
- If a live map shows a confirmed open corridor from the current position toward a relevant branch, continue along it rather than switching to an unverified skill call or reversing direction without evidence.
- Re-entering a known entrance is justified only if it provides access to a **specific untested relevant branch** or if fresh evidence shows the prior exploration did not test the needed route. Do not re-enter simply to repeat a familiar landing and retrace familiar ground.

## Skill availability and tool discipline

- The **current skill-library listing is authoritative**. Call `run_skill` only with an exact ID explicitly present in the current listing, or an ID whose execution has already succeeded and remains verified callable.
- **Never infer a callable ID** from a memory entry, skill record, title, prior trajectory, reasoning text, a successful add operation, or a plausible name. A skill record returned by `process_skill` is not proof that the skill can be executed. A successful skill-add result is not proof either.
- Before relying on an unfamiliar navigation skill, inspect its description or code when possible. Pass the destination using the skill’s supported arguments; mentioning a destination in reasoning does not set its target.
- If `run_skill` returns **“not found,” blacklist that exact ID for the rest of the run**. Do not retry it, infer an alias, or guess another name—even if a matching record can be read or was just added.
- Do not spend repeated turns reading, adding, or guessing similar IDs after a skill is unavailable. If no suitable callable skill exists, use controlled short movement or develop a new executable skill deliberately; then use it only when its exact ID is available and its implementation supports the needed arguments.
- Do not claim that a newly added skill is callable until the current skill listing actually shows it or an execution has succeeded. If it is unavailable, stop trying it and switch to live-map analysis plus controlled movement.
- A **repeatable implementation error** is not fixed by retrying the same skill. `navigate_bfs` has errored with `name 'globals' is not defined`; do not call it again unchanged. Use it only if its implementation has actually been fixed and verified, otherwise use an available alternative or controlled short movement.
- Do not spend an action on tool administration alone when the step must end with a game action. After any necessary memory or skill work, finish with a game action as required.

### Skill IDs already confirmed “not found”

Do not call any of these again:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `live_grid_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`.

## NPCs, trainers, battles, and dialogue

- If movement preview marks an NPC tile blocked, a directional press will not pass through it; it may only change facing. Verify position and facing before treating it as movement.
- To interact with an adjacent NPC, face them and press A. If interaction fails, check adjacency and facing before trying again.
- If a trainer blocks a corridor, interact from an adjacent tile and resolve any battle if required. Afterwards, inspect the live map and connected component again; do not assume the sprite disappears or access changes.
- If interaction produces ordinary dialogue rather than a battle, advance it only as needed, verify that control returns, and test a reachable bypass or different route. Do not repeatedly interact with the same NPC without new evidence.
- Choose actions from the **visible battle screen**, not overworld coordinates. At battle introduction text, press A once and inspect. At a command menu, use the visible cursor and options.
- In trainer battles, continue through distinct move results, fainting, EXP, next-Pokémon prompts, and victory or reward text until overworld control returns. Unchanged overworld coordinates during battle are normal; movement warnings in battle are not evidence that the battle action failed.
- At a standard command menu, choose FIGHT and a suitable move based on the opponent, available moves, and observed effectiveness. Avoid unnecessary switches when the active Pokémon can win efficiently; check HP, status, and PP before consequential battles.
- At the standard wild-battle command menu, RUN is lower-right: from FIGHT, move DOWN to ITEM, then RIGHT to RUN. **Check the visible cursor after each directional input** rather than assuming it moved as intended.
- Selecting RUN or seeing an escape message does not prove the battle has ended. Advance the message with A, then verify overworld control before resuming navigation.
- Wild encounters can interrupt navigation. Resolve the visible battle first, then resume from the **fresh post-battle position**. Do not restart the route or backtrack to an earlier warp solely because of the interruption. Trainer battles may not allow escape.
- After repeated wild encounters, account for the encounter interruption when choosing how many movement inputs to issue at once. Prefer one-step movement near junctions or when the next tile matters.

## Recent route observations

These are leads for the current run, not substitutes for the live map. Confirm current position and mode before acting.

### Mt. Moon

- On **MtMoonB1f**, the warp at `(25,9)` led to MtMoon1f at `(17,11)`. The MtMoon1f warp at `(25,15)` led back to B1F at `(25,15)`. Do not cycle through these transitions without a specific route hypothesis.
- The B1F warp at `(13,27)` led to MtMoonB2f at `(15,27)`. The B2F return at `(15,27)` led back to B1F at `(13,27)`. This lower-floor round trip was observed repeatedly and did not by itself advance the objective.
- A separate B1F warp at `(17,11)` was reached from the row-11 corridor and led to MtMoonB2f at `(25,9)`. Do not confuse this transition with the `(13,27)` connection. Assess the onward route from the live grid after landing.
- B2F targets `(21,17)` and `(6,7)` returned **No path found** from `(15,27)`. From `(21,24)`, targets `(21,17)` and `(25,9)` also returned **No path found** from their respective starting components. Do not repeat those targets unchanged.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Several other eastern/lower targets—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)`—returned **No path found** from their respective starting positions. Use the live grid to decide whether an untested relevant branch remains; do not infer that the entire floor is inaccessible.
- On B2F, the Rocket at `(15,22)` was approached from `(15,23)`. Interaction produced dialogue (“Darn it all! My associates won’t stand for this!”), not a battle. No evidence showed that the dialogue opened a passage or changed access. Do not interact again without new evidence.
- In the recent B2F eastern pocket, the player reached `(30,11)` and interacted with the Rocket at `(29,11)`. It produced ordinary fossil-related dialogue, not a battle; no access change was observed. The pocket’s tested adjacent tiles were blocked except the route back north. Do not revisit or re-interact without a specific new hypothesis.
- Recent B2F movement from `(25,11)` found DOWN did not move on repeated observations, while moving UP reached `(25,10)` and the east corridor was then traversed. Treat that failed southward step as specific to that position and live grid; do not keep pressing DOWN there or generalize it to the whole floor.
- On B1F, the lower corridor was manually traversed east along row `y=26` from around `(19,26)` to `(25,26)`. This confirms that the lower corridor is usable; it does **not** establish that every listed warp is reachable or that the exit has been found.
- The B1F east-side passage was manually traversed south from `(24,17)` through `(24,26)`. The lower corridor was then tested west to `(23,26)`, south to `(22,27)`, and east through `(25,27)`. These movements verify those local connections only. Do not continue along them without a specific relevant branch.
- Some B1F navigation calls from `(13,27)` returned “No path found” for `(13,16)` and `(27,3)`, and others returned `list index out of range`, while later manual movement along the lower corridor succeeded. Treat these results as target- or tool-specific, not proof the whole floor is disconnected.
- From B1F `(13,27)`, manual eastward movement along the lower corridor reached `(23,27)`, then the eastern shaft was followed north through `(24,26)`, `(24,25)`, `(24,23)`, `(24,21)`, `(24,19)`, `(24,17)`, and `(24,16)`. The path reached the known warp at `(25,15)`, which returned to MtMoon1f. This confirms the local shaft and transition, **not** access to the upper B1F exit or objective.
- On MtMoon1f, the warp at `(25,15)` led to MtMoonB1f at `(25,15)`. This transition is verified; the onward route from each landing must still be checked on the live grid.
- On MtMoon1f, movement verified a corridor from `(25,14)` west through `(24,13)`, `(23,13)`, `(22,13)`, and `(21,13)`. The direct west route was blocked near `(19,13)` and `(19,12)`; the eastern-side corridor at `(20,12)` and `(20,11)` was walkable. These observations do not establish a route to the western floor warp.
- On MtMoon1f, from `(26,7)`, `(32,7)` and `(32,9)` were reachable. A longer target from the east side returned **No path found**, so test reachable nearby passages rather than retrying it unchanged.
- On MtMoon1f, the player reached `(31,11)` during partial navigation, then moved through `(31,12)`, `(31,13)`, and down to `(31,23)`. This verifies a southbound passage there but not a connection to the far southern exit. A later navigation attempt toward `(15,35)` stopped at `(31,16)` because the grid became unavailable; that is partial movement, not proof the exit is unreachable.
- A trainer battle on MtMoon1f at `(31,27)` was successfully completed with Charmeleon using Ember against a Bug Catcher’s Metapod and Caterpie. Charmeleon defeated a Youngster’s two Rattata and Zubat using Ember, ending that battle at 41/57 HP. The unchanged overworld coordinates and movement warnings during battle were normal; overworld control returned after advancing the reward message.
- Wild Zubat and Geodude encounters have interrupted navigation on Mt. Moon. Escape was successful, but the escape message had to be advanced with A before overworld control was confirmed. Resume from the fresh post-battle location.
- Recent MtMoon1f exploration manually followed the eastern/lower passage from `(25,15)` down through `(25,33)`, then west to `(23,33)` and `(21,33)`. The attempted interaction with a suspected Potion object at `(20,33)` did not visibly collect an item or open a passage. Do not assume the item blocks the route or that interaction succeeded; inspect the live object list and preview.
- The lower-east area had apparent barriers around `(20,32)` and `(19,33)`. A read-only connected-component check from `(22,28)` reported the southern exit warp `(14,35)` reachable, contradicting the earlier visual guess that the component was isolated. Treat that as evidence to find the actual route—not permission to guess a direct southward move.
- A DOWN press from `(22,28)` did not produce an observed position change; the subsequent state showed a wild-battle introduction. Handle the visible battle first, then confirm the fresh overworld position and use the actual grid/path evidence. Do not assume the attempted move succeeded or that the battle result explains the movement.
- The observed MtMoon1f outside exit returns to Route4. This transition is **not proof of completion**, but neither is it evidence that Route4 is irrelevant. If the live objective is to reach Cerulean, inspect Route4 after arriving and follow its reachable route toward the objective.
- In the latest observed MtMoon1f traversal, the player entered at `(14,35)`, moved north along the corridor to `(14,22)`, then followed an eastbound corridor along row `y=22` to `(21,22)`. From there a northbound channel was traversed to `(21,11)`. These are confirmed local passages; they do not by themselves establish access to a particular warp.
- On the latest MtMoon1f attempt, the player reached `(11,17)` and moved north to `(11,15)` before a wild Zubat interrupted navigation. After completing the battle, confirm the fresh overworld position and continue from there; do not restart the route from the entrance or assume the interrupted movement failed.

### Route 3 and Route 4

- From Route4, moving south from `(8,17)` transitioned to Route3 at `(58,0)`. Pressing UP at that Route3 edge returned to Route4; this round trip is known and unproductive by itself.
- Route3’s north-edge transition at `(57,0)` returned to Route4 at `(7,17)`. This is verified and not an onward route toward Cerulean by itself.
- Route3’s east-side pocket around `x=56–63`, `y=0–9` was explored in the recent trajectory. Movement around `(56,8)`, `(59,8)`, `(59,7)`, and `(59,6)` succeeded, but the pocket exploration did not establish a relevant onward transition. The UP move from `(56,8)` toward a down-ledge did not move. Do not cycle into this pocket or return through its known Route4 connection without a distinct, evidence-based hypothesis.
- Route4’s southern ledge at `(12,17)` was reached from `(12,16)` and transitioned to Route3 at `(62,0)`. This is another verified return connection, not progress toward Cerulean by itself.
- Do not infer that Route3’s east edge connects onward just because a map description mentions an edge. A RIGHT press from `(62,0)` reached `(63,0)`; the following evidence showed no useful onward route. Do not repeatedly test the same edge or loop through the known north return.
- On Route4, northward tests into down-ledge tiles at `(17,10)`, `(18,10)`, and `(19,10)` did not move the player. The western opening at `(13,10)` did allow northward movement through `(13,9)` and `(13,8)`. Do not repeat the same blocked ledge test.
- From Route4 at `(15,4)`, target `(24,6)` had no path on the current grid, but `(18,6)` was reachable. Moving UP from `(18,6)` entered MtMoon1f at `(14,35)`. This is a verified transition, not evidence that re-entering Mt. Moon is the best next step.
- In recent Route4 movement, positions `(12,16)`, `(12,15)`, `(12,14)`, and `(18,14)` were reached. Some other targets—including `(11,5)`, `(12,12)`, `(18,5)`, and `(24,5)`—failed or were unreachable from their respective starting positions. Treat these as **position- and component-specific results**, not proof that all Route4 entrances are globally inaccessible. Do not retry a failed target unchanged; confirm fresh position and inspect the live grid first.
- Several Route4 skill calls reported partial movement or tool discrepancies. A skill’s returned final position can differ from the bundled state; use the result as a lead and confirm from fresh state before moving again.
- Do not repeatedly re-enter Mt. Moon from Route4 solely because a route toward Cerulean is uncertain. Inspect the current outside map and test its relevant reachable branches first.
- In the most recent Route4 traversal, the player moved north from `(15,11)` through the western opening at `(13,10)`, then along the upper corridor toward the entrance at `(18,5)`. The entrance at `(18,5)` was reached from `(18,6)` and led to MtMoon1f at `(14,35)`. This confirms the entrance and landing; it does not by itself justify repeating the same round trip.

## Memory and adaptation

- Read relevant memory when a verified mechanic or route could change the next decision. Prefer current live evidence over stale or speculative notes.
- Store verified mechanics, routes, trainer encounters, and transitions with `process_memory`, including what was pressed and what changed. Label unverified ideas as candidates and record failed tests that disprove an assumption.
- Update or qualify memory when live evidence contradicts it. A requested waypoint, map label, skill intention, or narrative summary is not proof of arrival.
- After an important transition or new-floor landing, update the route ledger so the next decision does not repeat an unproductive route.
- Record whether a trainer encounter changed access—or failed to change it—and reassess from the live map.
- Do not reread the same memory or skill record if it cannot change the next action. Do not let tool administration, speculative skill-name searches, or repeated route narration replace route progress.
- If the current position is unknown because the last action’s result is ambiguous, spend the next decision confirming the live state; do not plan from an assumed position.
- When repeated tests show that a route is a loop or dead end, **stop narrating new possibilities for that same branch**. Record the exact result, select a distinct reachable component or candidate transition, and state what new evidence that test is expected to produce.
- If a route hypothesis is based only on a previous BFS reachability result, verify it against the **current** position and map before taking the next step. A path that was reachable from another position or component is not proof that the present route is connected.
- Finish the step with an allowed game action: use a verified navigation skill for longer same-map movement, or controlled input for dialogue, menus, transitions, and short or uncertain movement.
