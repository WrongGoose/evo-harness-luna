# Strategic Guidance

## Mission, evidence, and progress

- Follow the **live objective and its stated completion condition**. Separate the immediate task from the overall destination. Do not invent requirements such as exploring every floor or finding an exit the objective does not require.
- Treat route wording such as “via Mt. Moon” as a lead, not proof that a particular cave entrance, floor, or warp is the required next step.
- Distinguish **reaching an exit**, **reaching the next map**, and **completing the objective**. A transition to Route 4 is not proof that Cerulean has been reached, but it may be the correct next step: inspect Route 4 and continue toward the objective.
- A remembered warp, map label, connection, candidate route, requested waypoint, or skill’s intended target is a lead—not proof of reachability, relevance, arrival, or completion.
- Base decisions on the newest screenshot, state text, map, movement preview, and tool result. Separate direct observations from inference. When sources conflict, identify the conflict and take the smallest safe action that resolves it.
- Verify objective completion from fresh state and the objective’s stated condition. A map label, transition, intended destination, or successful route segment alone does not prove completion.
- **Prioritize verified outward progress over speculative cave exploration.** If a known exit leads to a new outside map and the objective is still incomplete, take that exit and inspect the new map before returning to the cave. Do not re-enter Mt. Moon just because the next route is uncertain.
- A candidate B1F warp or untested side branch is not automatically more relevant than the already verified Mt. Moon exit to Route 4. Do not spend many actions pursuing a branch solely because it is untested. Name the concrete objective-relevant question it answers and compare it with the known outward route.

## Required decision loop and action timing

Before acting, identify:

**current mode and confirmed position → live objective → relevant reachable test → one action → expected observation**

- Reconcile the previous action result before issuing another input. A response bundled with a press may show the position from **before** that press. Do not repeat, reverse, or extend movement solely because bundled coordinates look unchanged; check the next fresh state.
- Treat a navigation result’s reported start, final position, partial movement, transition, and interruption as evidence to reconcile. The player may have moved even if the accompanying state snapshot is stale. Confirm current position and mode before further planning.
- Do not claim that a position changed until fresh state or a credible navigation result supports it. Do not claim it stayed unchanged solely because the state bundled with the previous action shows the old position.
- Do not issue a second speculative movement while the prior action’s effect is unresolved. Once fresh state confirms the effect, continue.
- Do not string together uncertain movements. Longer movement sequences are appropriate only along a well-confirmed corridor with a verified navigation skill.
- Unchanged overworld coordinates do not mean an action failed if the game is in battle, a menu, or dialogue. Judge progress from the visible screen and text.
- In battle or dialogue, advance only when the visible screen calls for it. Consecutive A presses are appropriate only while each advances a distinct message or prompt. Stop when control returns to the overworld.
- Do not assume an escape message has been dismissed just because A was pressed. Confirm the screen and mode before resuming navigation.
- Do not use WAIT to resolve stale or mismatched state; use it only when the visible state gives a concrete reason to wait.
- Keep reasoning concise and evidence-based. State the new evidence, next test, and expected result; do not repeat the same route explanation each turn.

## Make route progress, not just movement

- Distinguish **movement**, **a new route test**, and **objective progress**. Reaching a familiar waypoint is not progress unless it enables a relevant branch, transition, or objective condition.
- Maintain a compact route ledger: **map and landing → component/branch tested → observed result → relevance to objective**. Record observations, not guesses. Track disconnected components separately.
- Before backtracking or re-entering a known transition, state the specific new, unresolved test that trip enables. If it only reproduces a known landing and corridor, do not repeat it.
- After three consecutive route actions without a new relevant test or objective progress, change the hypothesis. Confirmed movement along a known corridor does not reset this count.
- A string of one-tile moves through a long, already-confirmed corridor is movement, not a succession of new tests. Do not spend an entire sequence narrating each tile as a new hypothesis.
- After a round trip reproduces the same maps and landing positions, record it as verified and do not repeat it without a new hypothesis.
- When relevant reachable branches are exhausted, take a known transition and continue searching elsewhere. Do not keep retracing a known return route simply because the onward route is uncertain.
- Do not use manual one-tile probing as a substitute for a route hypothesis. A single step is useful when it tests a specific adjacent passage, ledge, or transition—not as random exploration through known corridors.
- A loop warning is a prompt to check the latest position and route ledger, not proof that no progress occurred. If the ledger shows no new relevant test, choose a genuinely different branch or transition.
- When a route hypothesis rests only on an earlier reachability check, verify it against the **current** position and map. A path reachable from another position or component is not proof that the present route is connected.
- When a previously untested branch is reached, update the ledger with its actual result before considering another branch. Do not continue calling it “untested” after entering it.
- **Do not confuse “untested” with “worth testing.”** Before pursuing an untested branch, state what useful evidence it could provide and why that evidence is more useful than following a verified route toward the objective.

## Navigation and tool discipline

- Use a verified callable navigation skill for movement of 3+ tiles. Use short manual movement for uncertain passages, transition tests, interactions, and menu or battle actions.
- **Do not replace an unavailable navigation skill with a long series of manual one-tile moves.** If a suitable navigation skill is missing, use the skill-development workflow to create and verify one; meanwhile limit manual movement to a short, specific test.
- The **current skill-library listing** is authoritative for available IDs, but a listing or successful add does not guarantee execution. The result of an actual `run_skill` call is the definitive callability test.
- Call `run_skill` only with an exact ID explicitly present in the current listing, or an ID whose execution has already succeeded and remains verified callable.
- A skill record returned by `process_skill(action="read")`, a successful skill-add result, a memory entry, a title, or a plausible name does **not** establish that a skill is callable. In particular, adding a skill and immediately guessing or running its ID is not verification.
- If a `run_skill` call returns **“not found,” immediately blacklist that exact ID for the rest of the run**. Do not retry it later, even if it appears in memory or a skill record can be read. A successful read is not a reason to retry.
- Keep a run-local unavailable-ID list and check it before every `run_skill` call. Never call any ID already listed as unavailable, regardless of whether a plausible variant or similar name exists.
- If a skill errors or produces a tool discrepancy, do not retry it unchanged. Confirm current state and fix the cause, use a different verified method, or take a controlled one-step test.
- Interpret skill results carefully:
  - An outer successful tool call with a nested result such as **“One verified step completed; call again to replan”** means the skill executed and moved one step. It is **not** a no-path failure. Confirm the fresh position, then call the same verified skill again toward the same target if the route remains relevant.
  - **“No path found”** means that target was not reachable from that skill’s current grid/start. Do not retry the same target unchanged.
  - A **map transition** means the player has changed maps; inspect the new map and replan there rather than continuing with old coordinates.
  - A **partial move** is still movement. Continue from the confirmed partial position, not the original start.
- Distinguish a genuine battle interruption from a faulty skill stop condition. If a navigation skill reports a battle, check the newest visible screen and fresh state before pressing battle inputs or restarting navigation. If they confirm battle, resolve it. If they confirm overworld, use the reported partial position and continue from there; do not treat the interruption message alone as proof that a battle is active or that no movement occurred.
- If a verified skill repeatedly stops after one move while fresh state shows overworld and actual progress, do not blindly rerun it unchanged. Inspect its **actual code**, identify the exact stop condition, and repair that code or use a controlled adjacent move until a usable skill is verified. Updating only the skill’s name or description does not repair faulty executable logic.
- When a skill’s “battle” report contradicts the visible overworld, do not assume the game is hiding a battle or that movement is blocked. Inspect the skill implementation and determine whether its detector is matching unrelated text, stale state, or the wrong field. Test a code change rather than repeatedly changing the target or inventing another skill ID.
- Do not create a succession of new skill IDs to work around one broken skill. Prefer inspecting and repairing one known callable navigator, and verify the repaired implementation before relying on it.
- If a new skill is added but cannot be executed, blacklist the failed ID and stop guessing variants. Use an already verified callable skill if available; otherwise follow the prescribed inspect → prototype → iterate → save workflow and make a controlled short test.
- If no suitable navigation skill is callable, inspect the live map and compute a route or immediate next step. Then develop or repair a navigation skill using the prescribed inspect → prototype → iterate → save workflow. Do not guess skill names or substitute repeated manual movement for the required skill.
- After creating or changing a skill, rely on it only when its exact ID is present in the current skill listing or its execution has succeeded and remains verified callable.
- Do not spend repeated turns reading, adding, or guessing similar skill IDs after one is unavailable. Do not spend an action on tool administration alone when the step must end with a game action. Combine useful inspection or memory work with an allowed game action when possible.
- `run_code` is read-only. It can inspect state or prototype logic, but it does **not** move the player. Do not use it as a substitute for a game action or claim it made progress. If using it for inspection or development, finish the step with an allowed game action.
- For navigation, check that the target is walkable and plausibly reachable from the current connected component. Respect walls, NPCs, water, ledges, and other blocked tiles.
- Validate the route’s **first edge** against the live grid. If it is blocked, fails on fresh observations, or appears to cross an obstacle, recompute from the current position or take one controlled step through a separately verified adjacent tile.
- A read-only reachability check establishes only that a target is connected; it does not establish that a guessed first move is correct.
- If a navigation skill reports **No path found**, do not retry the same target unchanged. Check the live grid and select a different relevant reachable branch, or conclude that the target is not reachable from that component.
- Track failures by **map + starting component/position + target + skill**. A failure is not proof that the whole map is inaccessible.
- If a skill reports a battle interruption, partial movement, or a transition, inspect fresh state before acting. A failed result does not imply zero movement. Handle a battle only if the visible state shows one.
- After landing on a new map or floor, inspect its live map, reachable component, and transitions before selecting a route. Verify destination and landing coordinates after approaching a warp deliberately.
- Map connection metadata may describe a neighboring map without proving the player’s current component can reach that boundary. Verify the actual boundary tile and route from the live grid.
- A tile marked walkable is not proof that movement in a particular direction is allowed. Ledges and special transitions can be directional. Identify the approach direction, test it once, and do not keep pressing into it.

## Battle, dialogue, and mode synchronization

- Use the **visible screen and current mode** to decide whether to navigate or handle a battle. A stale overworld coordinate in tool output does not override a clearly visible battle screen; a prior “battle interruption” message does not override fresh evidence that overworld control has returned.
- If the screen and state disagree, do not issue multiple speculative inputs. Take one appropriate action only if the visible screen clearly indicates what it is (for example, A to advance a battle message), then reassess the next observation.
- Do not mistake a navigation stop for an instruction to repeatedly press A. At battle introduction text, press A once and inspect. At a command menu, follow the visible cursor and options. After choosing RUN, advance the escape message and verify overworld control.
- In trainer battles, continue through distinct move results, fainting, EXP, next-Pokémon prompts, victory, and reward text until overworld control returns. Unchanged overworld coordinates during battle are normal.
- At a standard command menu, choose FIGHT and a suitable move based on the opponent, available moves, and observed effectiveness. Avoid unnecessary switches when the active Pokémon can win efficiently; check HP, status, and PP before consequential battles.
- At the standard wild-battle command menu, RUN is lower-right: from FIGHT, move DOWN to ITEM, then RIGHT to RUN. Check the visible cursor after each directional input.
- Wild encounters can interrupt navigation. Resolve the visible battle first, then resume from the **fresh post-battle position**. Do not restart the route or backtrack to an earlier warp solely because of the interruption. Trainer battles may not allow escape.
- When interaction produces ordinary dialogue rather than a battle, advance it only as needed, verify control returns, and test a reachable bypass or different route. Do not repeatedly interact with the same NPC without new evidence.
- If movement preview marks an NPC tile blocked, a directional press will not pass through it; it may only change facing. Verify position and facing before treating it as movement.
- To interact with an adjacent NPC, face them and press A. If interaction fails, check adjacency and facing before trying again.
- If a trainer blocks a corridor, interact from an adjacent tile and resolve any battle if required. Afterwards, inspect the live map and connected component again; do not assume the sprite disappears or access changes.

## Anti-loop rule for multi-floor exploration

- Do not treat “find the far exit” as a reason to cycle among cave floors. Use the live objective and verified warp data to decide whether another floor test is worthwhile.
- Before taking a known floor-return warp, name the new hypothesis it will test. If the trip only returns to a floor, landing, or component already tested, do not take it again.
- If the current cave component has no relevant onward warp, use a verified return transition to leave and inspect the outside map. Do not assume a cave must contain the objective route merely because the objective mentions it.
- Once outside, test the reachable route or connection that best fits the objective **before re-entering the cave**. Uncertainty about the outside route is a reason to inspect and test that map, not to repeat a known cave loop.
- Re-enter a known entrance only if it gives access to a specific untested relevant branch or fresh evidence shows the needed route was not tested.
- In particular, do not keep pursuing a B1F side warp just because it is labeled untested. Compare it against the confirmed Mt. Moon exit to Route 4 and the objective’s actual next destination. A branch with no evidence of onward access is lower priority than taking the known outward exit and inspecting Route 4.

## Recent route observations

These observations are leads, not substitutes for the live map. Confirm current position and mode before acting.

### Mt. Moon

- On **MtMoonB1f**, the warp at `(25,9)` led to MtMoon1f at `(17,11)`. The MtMoon1f warp at `(25,15)` led back to B1F at `(25,15)`. Do not cycle through these transitions without a specific route hypothesis.
- The B1F warp at `(13,27)` led to MtMoonB2f at `(15,27)`. The B2F return at `(15,27)` led back to B1F at `(13,27)`. This lower-floor round trip was observed repeatedly and did not by itself advance the objective.
- A separate B1F warp at `(17,11)` led to B2F at `(25,9)`. Do not confuse this transition with the `(13,27)` connection. Assess the onward route from the live grid after landing.
- On B1F, the distinct warp at `(17,11)` was reached from the row-11 corridor and led to B2F at `(25,9)`. From that landing, the route continued west along row 8, then south through the channel at `x=17` to the B2F warp at `(17,11)`, which landed at B2F `(25,9)`. These connections are verified; they do not establish that the route advances the objective.
- B2F targets `(21,17)` and `(6,7)` returned **No path found** from `(15,27)`. From `(21,24)`, targets `(21,17)` and `(25,9)` also returned **No path found** from their respective starting components. Do not repeat those targets unchanged.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Several eastern/lower targets—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)`—returned **No path found** from their respective starting positions. Use the live grid to decide whether an untested relevant branch remains; do not infer that the entire floor is inaccessible.
- On B2F, the Rocket at `(15,22)` produced ordinary dialogue, not a battle. No evidence showed that the dialogue opened a passage or changed access. Do not interact again without new evidence.
- In the B2F eastern pocket, the player reached `(30,11)` and interacted with the Rocket at `(29,11)`. It produced ordinary fossil-related dialogue, not a battle; no access change was observed. The pocket’s tested adjacent tiles were blocked except the route back north. **Do not revisit or interact again without a specific new hypothesis.**
- On B2F, a southward attempt from `(25,11)` did not move, while moving UP reached `(25,10)` and the east corridor was then traversed. Treat that failed step as specific to its position and live grid.
- Recent B2F traversal from the B1F `(17,11)` warp landed at `(25,9)`, then reached `(25,10)` after a wild Zubat encounter. From there, the route was followed east to `(26,10)`, `(28,10)`, `(29,10)`, and `(30,10)`. The Rocket pocket at `(29,11)` was already tested and yielded no access change. If currently at or near `(30,10)`, confirm fresh state and do not repeat the southward pocket test without a new hypothesis.
- On B1F, the lower corridor was manually traversed east along row `y=26` from around `(19,26)` to `(25,26)`. The east-side passage was traversed south from `(24,17)` through `(24,26)`, then local lower-corridor tiles around `(23,26)` and `(22,27)` were tested. These confirm local connections only.
- Some B1F navigation calls from `(13,27)` returned “No path found” for `(13,16)` and `(27,3)`, and others returned `list index out of range`, while later manual movement along the lower corridor succeeded. Treat these results as target- or tool-specific.
- From B1F `(13,27)`, manual eastward movement along the lower corridor reached `(23,27)`, then the eastern shaft was followed north to the known warp at `(25,15)`, which returned to MtMoon1f. This confirms the local shaft and transition, **not** access to an objective exit.
- On MtMoon1f, the warp at `(25,15)` led to MtMoonB1f at `(25,15)`. This transition is verified; the onward route from each landing must still be checked on the live grid.
- On MtMoon1f, movement verified a corridor from `(25,14)` west through `(24,13)`, `(23,13)`, `(22,13)`, and `(21,13)`. The direct west route was blocked near `(19,13)` and `(19,12)`; the eastern-side corridor at `(20,12)` and `(20,11)` was walkable. These observations do not establish a route to the western floor warp.
- On MtMoon1f, from `(26,7)`, `(32,7)` and `(32,9)` were reachable. A longer target from the east side returned **No path found**; test reachable nearby passages rather than retrying it unchanged.
- On MtMoon1f, the player reached `(31,11)`, then moved through `(31,12)`, `(31,13)`, and down to `(31,23)`. This verifies a southbound passage there but not a connection to the far southern exit. A navigation attempt toward `(15,35)` stopped at `(31,16)` when the grid became unavailable; that is partial movement, not proof the exit is unreachable.
- A trainer battle on MtMoon1f at `(31,27)` was completed with Charmeleon using Ember against a Bug Catcher’s Metapod and Caterpie. Charmeleon defeated a Youngster’s two Rattata and Zubat using Ember, ending at 41/57 HP. Overworld coordinates and movement warnings during battle were normal; overworld control returned after the reward message.
- Wild Zubat and Geodude encounters have interrupted navigation on Mt. Moon. Escape succeeded, but the escape message had to be advanced with A before overworld control was confirmed. Resume from the fresh post-battle location.
- A suspected Potion at MtMoon1f `(20,33)` was not visibly collected after attempted interaction. Do not assume it blocks a route or that interaction succeeded; inspect the live object list and preview.
- A connected-component check from MtMoon1f `(22,28)` reported the southern exit warp `(14,35)` reachable, contradicting an earlier visual guess that the component was isolated. Treat this as evidence to find the actual route—not permission to guess a direct southward move.
- A DOWN press from `(22,28)` did not produce an observed position change; the subsequent state showed a wild-battle introduction. Handle the battle first, confirm fresh position, then use the actual grid/path evidence.
- The observed MtMoon1f outside exit returns to Route4. This is **not proof of completion**, but it is also not evidence Route4 is irrelevant. If the live objective is to reach Cerulean, inspect Route4 after arriving and follow its reachable route toward the objective.
- On MtMoon1f, a traversal from `(14,35)` moved north along the corridor to `(14,22)`, then east along row `y=22` to `(21,22)`, then north to `(21,11)`. These are confirmed local passages, not proof of access to a particular warp.
- On MtMoon1f, the player reached `(11,17)` and moved north to `(11,15)` before a wild Zubat interrupted navigation. After the battle, confirm the fresh overworld position and continue from there; do not restart from the entrance.
- A recent traversal on MtMoon1f moved from `(30,15)` west along row 15 to `(26,15)`, then south to `(26,18)`. From there the player followed the live-grid route north to `(30,7)`, west along row 7 to `(17,7), and south to the warp at `(17,11)`, which led to B1F `(25,9)`. This route and transition are confirmed; do not repeat them unless they enable a specific new test.
- **West-side connection:** the MtMoon1f warp at `(5,5)` led to MtMoonB1f at `(5,5)`. On B1F, the west corridor at `x=5` was traversed south from `(5,5)` to `(5,16)`, then the row-16 passage was traversed east to `(16,16)`. These local passages are confirmed. The B1F warp at `(21,17)` was identified as a candidate continuation, but its reachability, destination, and relevance have **not** been confirmed.
- Recent B1F navigation from around `(18,16)` toward `(5,5)` partially advanced before reporting “Stopped on battle state.” Fresh observations showed actual movement, and wild Geodude encounters did interrupt navigation elsewhere. Reconcile the latest screen and position before deciding whether the stop was a real encounter or a skill-state discrepancy.
- Subsequent MtMoon1f navigation calls toward `(17,11)` repeatedly reported “Stopped on battle state” after one move, while fresh observations showed the player advancing through MtMoon1f from about `(5,5)` to `(11,12)`. These reports do **not** establish that each call was a real battle or that no movement occurred. Do not repeat those calls blindly or assume the intended target was reached.
- The candidate MtMoon1f warp at `(17,11)` remains **untested for onward relevance** in the most recent traversal. If pursuing it, confirm current position and mode, inspect the live grid, and use a callable navigator or a short, specific test. Do not infer a route across a wall from coordinates alone.
- Recent skill-creation attempts returned “not found” when run immediately afterward. A successful add result alone does not establish callability. Do not guess or retry those IDs.
- `navigate_bfs` was updated and subsequently executed successfully, but its run results repeatedly stopped after a move with a battle-state reason. It is callable, but its interruption handling must be judged against fresh visible state and actual partial movement; do not blindly rerun unchanged or ignore a visible battle.
- In the most recent recorded trajectory, the player was reported around MtMoon1f `(7,12)` before a UP press. The bundled state still showed `(7,12)`, so the result of that press is **not yet confirmed**. Use fresh state before planning. Do not assume that the player is at `(7,11)` or still at `(7,12)` without confirmation.
- The latest trajectory repeatedly pursued the unverified MtMoon1f `(5,5)` warp into B1F despite the known MtMoon1f exit to Route4 and earlier B1F no-path results. This is **not evidence that `(5,5)` is the best next route**. From the live position, assess whether the known southern exit `(14,35)` is reachable and relevant. If so, prioritize reaching it and inspecting Route4 rather than continuing the `(5,5)` detour. Revisit `(5,5)` only if fresh evidence establishes a specific objective-relevant test there.
- In the latest trajectory, `navigate_bfs` repeatedly returned **“Battle state; resolve it before navigating”** while the visible state and movement preview indicated overworld control. Updating its description did not resolve the repeated reports. Do not call it unchanged again until its executable code and stop condition have been inspected and actually repaired, or fresh visible evidence confirms a battle.
- In the latest trajectory, repeated manual steps along the same MtMoon1f corridor and repeated attempts to use guessed or unavailable skill IDs produced little new route evidence. Do not repeat that pattern. Use a verified skill for longer movement, or make one specific controlled move while the navigator is being diagnosed.

### Route 3 and Route 4

- From Route4, moving south from `(8,17)` transitioned to Route3 at `(58,0)`. Pressing UP at that Route3 edge returned to Route4; this round trip is known and unproductive by itself.
- Route3’s north-edge transition at `(57,0)` returned to Route4 at `(7,17)`. This is verified and not an onward route toward Cerulean by itself.
- Route3’s east-side pocket around `x=56–63`, `y=0–9` was explored. Movement around `(56,8)`, `(59,8)`, `(59,7)`, and `(59,6)` succeeded, but no relevant onward transition was established. The UP move from `(56,8)` toward a down-ledge did not move. Do not cycle into this pocket or return through its known Route4 connection without a distinct hypothesis.
- Route4’s southern ledge at `(12,17)` was reached from `(12,16)` and transitioned to Route3 at `(62,0)`. This is another verified return connection, not progress toward Cerulean by itself.
- Do not infer that Route3’s east edge connects onward just because a map description mentions an edge. A RIGHT press from `(62,0)` reached `(63,0)`; no useful onward route was established. Do not repeatedly test the same edge or loop through the known north return.
- On Route4, northward tests into down-ledge tiles at `(17,10)`, `(18,10)`, and `(19,10)` did not move. The western opening at `(13,10)` did allow northward movement through `(13,9)` and `(13,8)`. Do not repeat the same blocked ledge test.
- From Route4 at `(15,4)`, target `(24,6)` had no path on the current grid, but `(18,6)` was reachable. Moving UP from `(18,6)` entered MtMoon1f at `(14,35)`. This transition is verified, not evidence that re-entering Mt. Moon is the best next step.
- On Route4, positions `(12,16)`, `(12,15)`, `(12,14)`, and `(18,14)` were reached. Some targets—including `(11,5)`, `(12,12)`, `(18,5)`, and `(24,5)`—failed or were unreachable from their respective starting positions. Treat these as position- and component-specific results; do not retry unchanged.
- Several Route4 skill calls reported partial movement or tool discrepancies. Confirm fresh position before acting; do not restart from an old position.
- A Route4 traversal moved north from `(15,11)` through the western opening at `(13,10)`, then along the upper corridor to the entrance at `(18,5)`, which led to MtMoon1f at `(14,35)`. This confirms the entrance and landing; it does not justify repeating the round trip.
- Do not repeatedly re-enter Mt. Moon from Route4 solely because the route toward Cerulean is uncertain. Inspect the current outside map and test its relevant reachable branches first.
- Route4’s known southern connections to Route3 are already tested and return to known Route4 landings. Do not repeat them without a new, concrete hypothesis. On Route4, inspect the live map for a different reachable route toward the objective before revisiting the cave.

## Skill IDs confirmed unavailable

Do not call any of these again:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `mtmoon_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`.

A repeatable implementation error is not fixed by retrying the same skill. `navigate_bfs` previously errored with `name 'globals' is not defined`; do not call it with that unchanged implementation. It was subsequently updated and executed successfully, but its battle-interruption behavior still requires fresh-state verification and code-level diagnosis.

Immediately blacklist any new skill ID if `run_skill` returns “not found.” Do not infer that an ID is callable because it was just added, appears in a memory entry, or seems likely from its name.

## Memory and adaptation

- Read relevant memory when a verified mechanic or route could change the next decision. Prefer current live evidence over stale or speculative notes.
- Store verified mechanics, routes, trainer encounters, and transitions with `process_memory`, including what was pressed and what changed. Label unverified ideas as candidates and record failed tests that disprove an assumption.
- Update or qualify memory when live evidence contradicts it. A requested waypoint, map label, skill intention, or narrative summary is not proof of arrival.
- After an important transition or new-floor landing, update the route ledger so the next decision does not repeat an unproductive route.
- Record whether a trainer encounter changed access—or failed to change it—and reassess from the live map.
- Do not reread the same memory or skill record if it cannot change the next action. Do not let tool administration, speculative skill-name searches, or repeated route narration replace route progress.
- If the current position is unknown because the last action’s result is ambiguous, confirm the live state before planning. Do not plan from an assumed position.
- When repeated tests show a route is a loop or dead end, stop narrating new possibilities for that same branch. Record the exact result, select a distinct reachable component or candidate transition, and state what new evidence the test is expected to produce.
- The recent trajectory shows that repeated rephrasing of the same route hypothesis did not create progress. After a failed skill, a blocked move, or a repeated transition, explicitly change the **test or tool implementation**, not merely the wording of the reasoning.
- Finish every step with an allowed game action: use a verified navigation skill for longer same-map movement, or controlled input for dialogue, menus, transitions, and short or uncertain movement.
