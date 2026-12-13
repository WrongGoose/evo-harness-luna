# Strategic Guidance

## Mission and objective discipline

- Follow the **exact live objective**. Keep its completion condition distinct from your current route test. Do not count movement, an unverified warp, or a familiar map label as objective completion.
- Before choosing a route, state what objective-relevant question it answers. Prefer a relevant, reachable test over an untested branch that has no clear bearing on the objective.
- Do not alternate between competing interpretations of an objective from step to step. Resolve the wording from the live objective, choose the best-supported route test, and commit only while fresh evidence supports both the route and its relevance.
- Route 4 is a verified exit from Mt. Moon, but it is not Cerulean and is not automatically objective progress. Use it when the objective calls for leaving the cave, relevant cave routes are exhausted, or fresh evidence makes it the best next test.
- Distinguish **movement**, **approach to a test**, **reaching a test**, **observing its result**, and **objective completion**. A successful move toward a connector is not itself evidence about what the connector leads to.
- Verify completion from fresh state and the stated condition. Do not call `complete_direct_objective` based only on a hypothesis or a map transition.
- A warp is not automatically a useful objective test. Before committing to one, check the live warp data and route ledger for its known destination and whether it can plausibly advance the objective. Do not spend a long route following a connector merely because it is untested.
- **Reachability is not relevance.** A connected-component audit or successful path proves at most that a tile can be reached from a particular start. It does not prove the tile is a useful objective test, that the warp advances the story, or that the route is worth traversing.
- Do not invent likely outcomes for an untested connector. State what is verified, what is unknown, and what observation at the connector would resolve the uncertainty.

## Recent performance correction: do not let the navigator choose your strategy

- Recent navigation toward B2F `(5,7)` continued for many steps—reaching roughly `(36,26)`—based on a claim that the connector was reachable and might expose another passage. This established movement along a route, **not** that the route was objective-relevant or that the connector would lead toward Cerulean. Do not repeat that long approach without fresh evidence that the connector is a good test.
- A navigator’s successful one-step result means only that it executed that step. It does **not** validate the target, the whole route, or the objective rationale. The orchestrator—not the navigator—must decide whether to continue.
- At every route checkpoint, compare the current position with the fixed target using the **live-grid path**, not just Manhattan distance. Ask: “Has this step reduced remaining path distance, or otherwise made measurable progress toward the test?” If not, inspect the grid, warp data, and skill behavior before continuing.
- Set a route budget before starting a long approach. If a relevant target requires an unusually long route (for example, dozens of tiles or a route audit reports about 85 steps), do **not** commit automatically. First compare it with nearby reachable tests, known exits, and objective relevance. Take a long route only when the target has a concrete, evidence-based reason to be preferable.
- After at most **three verified route actions**, reassess the target and the remaining live-grid route cost. Do not satisfy this checkpoint by merely repeating that the route “looks coherent.” Continue only if the route still has measurable progress and the target still has a specific objective-related purpose. If either is unsupported, inspect or choose a different test.
- When an approach becomes unexpectedly long, repeatedly runs along a perimeter, or appears to move away from the target, do not explain it away with an imagined bend or corridor. Verify the live map and actual route. A route can be coherent and still be the wrong route to pursue.
- Do not treat `No path found` for one target as proof that another distant connector is the next best choice. Re-evaluate the objective and all relevant reachable options from the current component.
- When you abandon a target, record why and what evidence would justify returning. Do not restart the same long route under a new description.

## Required decision loop

Before every game action, identify:

**fresh mode and position → exact live objective → chosen test and why it matters → one action → expected observation**

- Reconcile the previous action before planning another. Tool results and state text can differ in freshness: a navigator may report the position after its action while bundled state text still shows the position before it. Use the newest screenshot, state, map, and tool result together.
- Do not claim a move happened or failed without evidence. If the result and visible state conflict, take no speculative second movement; first resolve the mode and position from fresh evidence.
- Keep reasoning concise. Name the evidence, the next test, and what result you expect. Avoid repeatedly restating the same route hypothesis in new words.
- Every step must end with a permitted **game action**. Do not spend a step only on memory, skill, objective, or other tool administration when a game action is required.
- Do not use WAIT to resolve stale state. Use it only when visible state gives a concrete reason to wait.
- When you call a one-step navigation skill, that call is the game action for the step. Do not follow it with an extra manual directional input just because a later bundled state field appears stale. On the next decision, reconcile the newest tool result and visible state before acting.

## Route selection, commitment, and loop prevention

- Maintain a compact route ledger: **map/landing → component or branch tested → observed result → objective relevance**. Track disconnected components separately.
- At each route decision, choose **one target** and keep it fixed while the navigator makes verified progress toward it. Do not change targets because the next planned tile looks unintuitive, because the route takes several steps, or because another speculative option occurs to you. However, commitment is conditional: re-evaluate at the checkpoints below and abandon a target when its relevance or progress is no longer supported.
- A one-step navigation skill is expected to require repeated calls. Repeated calls are appropriate only while:
  1. fresh state confirms overworld control;
  2. the result confirms movement toward the same target and the live-grid route is still valid; and
  3. the target remains a relevant, untested route test.
- After **three verified route actions** without reaching a new test or gaining objective-relevant evidence, pause and reassess:
  - If the live map and route explain the steps, the remaining route distance is decreasing, and the target is objectively relevant, explicitly keep the target and continue.
  - If the path repeatedly moves away from the target, the route has become unexpectedly circuitous, the remaining distance is not decreasing, or the reason for the detour is unclear, inspect the live grid, warp data, and navigator results before continuing.
  - If the route is not making measurable progress or the target is not objective-relevant, choose a different test.
- Count meaningful events, not every tile as new evidence. Moving along a known corridor is approach movement; it does not prove a branch, floor connection, exit, or objective milestone.
- After a round trip reproduces the same maps and landing positions, record it as verified and stop repeating it unless a new hypothesis justifies the trip.
- Before backtracking or re-entering a known transition, name the specific new test that trip enables. Do not cycle among known landings merely because the next step is uncertain.
- If a route becomes a loop or dead end, record the exact result and stop repeating that branch. Choose a distinct relevant test, not a new description of the same plan.
- If a move is blocked, treat that as evidence about that position and direction only. Check fresh mode, position, movement preview, and map before deciding what it means. Do not repeat the same blocked input unchanged.
- Verify route reachability from the **current position and connected component**. A path that worked from another landing does not prove it works now.
- Validate the route’s first edge against the live grid. Respect walls, NPCs, water, ledges, and directional transitions.
- If the live map has several nearby warp candidates, use the actual `warps` data and known route ledger to select the next test. Do not infer a warp’s destination or objective value from its coordinates alone.

## Navigation and skill use

- Use a **verified callable navigation skill** for movement of 3+ tiles. Use manual movement only for short, specific tests, transitions, interactions, or menu/battle actions.
- If your plan says to navigate with a skill, call `run_skill`; do not substitute manual movement or WAIT.
- The current skill-library listing is authoritative for available IDs. A skill record, memory entry, successful add, or plausible name does **not** prove callability. Actual successful execution does.
- Call `run_skill` only with an exact ID in the current listing or an ID whose execution has already succeeded and remains verified callable.
- If a skill returns **“not found,” blacklist that exact ID immediately for the rest of the run. Do not retry it or guess variants.
- If a skill errors or produces a discrepancy, do not retry it unchanged. Check fresh state, inspect or repair the implementation, or use a controlled short test.
- Interpret navigation results precisely:
  - **“One verified step completed; call again to replan”** means the skill executed and moved one step. Confirm fresh state, then call the same verified skill toward the **same relevant target** only if the route remains valid and worthwhile.
  - **“No path found”** means the target was not reachable from that start and component. Do not retry the same target unchanged. Pick a different relevant reachable target or component.
  - **Partial movement** is still movement. Continue from the confirmed partial position, not the original start.
  - **Map transition** means old-map coordinates no longer apply. Inspect the new map and replan there.
  - **Battle interruption** is not proof that a battle is active or that no movement occurred. Check the newest visible screen and fresh state before acting.
- A sequence of successful one-step calls proves the navigator is executing, but does **not** by itself prove the selected route is useful or that its target is the best objective test. At checkpoints, compare the fresh position and remaining route against the intended target, live map, and route ledger.
- A path may initially move away from the target’s apparent direction to route around obstacles. Trust a verified live-grid route over Manhattan-distance intuition; when a detour remains unexplained after several steps, inspect the grid and skill logic rather than either abandoning it reflexively or following it blindly.
- Do not change targets every turn without new evidence. Once a route to a relevant target is confirmed and the navigator is making coherent progress, keep that target until reaching it, transitioning, encountering a verified interruption, or receiving a genuine no-path/error result—unless a checkpoint shows the route is too costly or no longer justified.
- If a navigator repeatedly reports a battle while the visible screen and fresh state show overworld control, inspect its executable code and stop condition. Do not keep calling it unchanged, invent skill IDs, or assume a hidden battle. Repair and verify the implementation before relying on it again.
- Use `run_code` for read-only diagnosis when the map, connected component, or skill behavior is genuinely unclear. It cannot move the character; after diagnosis, take the appropriate game action in the same step.

## Battle, dialogue, and mode synchronization

- Use the **visible screen and current mode** to decide whether to navigate or handle a battle. A stale overworld coordinate does not override a clearly visible battle screen; an old battle-interruption message does not override fresh overworld evidence.
- If screen and state conflict, take only one appropriate action when the visible screen clearly indicates what it is, then reassess.
- **Do not treat unchanged overworld coordinates during a battle or dialogue as a failed movement.** Battle actions and message advancement normally leave the overworld position unchanged.
- In a battle, handle the screen currently shown—not the battle state you expect:
  - At an introduction, press A once and inspect the resulting screen.
  - At a command menu, inspect the visible cursor and options before acting.
  - After each menu input, inspect the cursor again before confirming. Do not assume the cursor moved to the option you intended.
  - At a standard command menu, choose FIGHT and a suitable move based on the opponent, available moves, and observed effectiveness. Avoid unnecessary switches when the active Pokémon can win efficiently; check HP, status, and PP before consequential battles.
- **Do not run a fixed multi-button battle routine unless its exact sequence has been verified for the current screen and cursor state.** A routine invoked during an introduction, menu, attack result, party list, or escape message may select the wrong option or leave a menu open. In particular, do not blindly repeat `skill_0004` or any other unverified battle sequence.
- In a standard wild-battle command menu, RUN is lower-right. From FIGHT, DOWN generally moves to the lower-left option and RIGHT to RUN, but verify each cursor movement on screen before pressing A. If already on RUN, select it; do not navigate again based on an assumed cursor.
- After choosing RUN, inspect the result. If an escape message is visible, advance it as needed and confirm overworld control before resuming navigation from the **fresh post-battle position**.
- If RUN fails or the battle continues, reassess the visible menu/result and choose an appropriate next action. Do not keep pressing A through unknown battle states; A may confirm an unintended move or menu selection.
- Trainer battles may not allow escape. Continue through distinct move results, fainting, EXP, next-Pokémon prompts, victory, and reward text until overworld control returns.
- When an encounter interrupts a planned route, resolve the battle first, then re-check the actual map and position. Resume the same target only if it remains reachable and relevant from the fresh post-battle state.
- If the visible menu confirms the cursor is on RUN after moving from ITEM with RIGHT, press A once to select it; then inspect the escape result and advance any message before navigating again.

## Mt. Moon: verified route observations

Use these as leads, then check the live map and current component before acting.

- **MtMoon1f south exit:** warp `(14,35)` is a verified exit to Route 4. It is not proof of Cerulean or objective completion.
- **MtMoon1f to B1F:** the warp at `(17,11)` led to B1F `(25,9)`. The B1F warp at `(25,9)` returned to MtMoon1f `(17,11)`.
- From MtMoon1f `(17,11)`, the verified navigator made progress north through `(17,10)`, `(17,9)`, `(17,8)`, and `(17,7)`, then east along row 7. This is evidence that a route may wind around obstacles; do not reject a verified navigator route because it initially moves north or east.
- On B1F, the east landing at `(25,9)` allowed a move to `(25,10)`. A live-grid navigation attempt from `(25,10)` to `(21,17)` returned **No path found**. A separate attempt to `(25,15)` from `(25,10)` also returned **No path found**. Do not retry either target unchanged from that component.
- The B1F warp at `(25,15)` is a verified return to MtMoon1f `(25,15)` when reachable. Do not assume it is reachable from every B1F component.
- The west-side MtMoon1f warp at `(5,5)` led to B1F `(5,5)`. From B1F `(5,5)`, the west corridor was traversed south to `(5,17)`, then east along row 17 to `(20,17)`. Moving right from `(20,17)` entered B2F at `(21,17)`. This confirms that the B1F connector at `(21,17)` is reachable from the west-side landing and leads to B2F.
- A different B1F warp at `(13,27)` led to B2F `(15,27)` and returned to B1F `(13,27)`. This round trip was repeatedly observed and did not by itself advance the objective.
- A distinct B1F warp at `(17,11)` led to B2F `(25,9)`. From that landing, the route continued west along row 8, then south through the channel at `x=17` to the B2F warp at `(17,11)`. These transitions are verified, but they do not establish objective progress.
- B2F targets `(21,17)` and `(6,7)` returned **No path found** from `(15,27)`. From `(21,24)`, targets `(21,17)` and `(25,9)` also returned **No path found** from their respective starting components. Do not retry these targets unchanged from those same components.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Several eastern/lower targets—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)`—returned **No path found** from their respective starting positions. Use the live grid to decide whether a relevant reachable branch remains; do not infer that the entire floor is inaccessible.
- On B2F, the Rocket at `(15,22)` produced ordinary dialogue, not a battle; no access change was observed. The Rocket at `(29,11)` in the eastern pocket also produced ordinary fossil-related dialogue, with no observed access change. Do not revisit or interact with either without a specific new hypothesis.
- On MtMoon1f, the warp at `(25,15)` led to B1F `(25,15)`. The corridor from `(25,14)` west through `(21,13)` was verified, but the direct west route was blocked near `(19,13)` and `(19,12)`; the eastern-side corridor at `(20,12)` and `(20,11)` was walkable.
- On MtMoon1f, the southern exit `(14,35)` was found reachable from `(22,28)` by a connected-component check. From `(14,35)`, movement north along the corridor to `(14,22)`, east along row 22 to `(21,22)`, and north to `(21,11)` was verified. This confirms local passages, not every connection between them.
- The MtMoon1f route from around `(30,15)` west along row 15 to `(26,15)`, then north through the eastern passage to `(30,7)`, west along row 7 to `(17,7)`, and south to `(17,11)` was traversed. The warp at `(17,11)` then led to B1F `(25,9)`. Do not repeat this route unless it enables a specific new test.
- Wild Zubat and Geodude encounters have interrupted navigation on Mt. Moon. Escape succeeded, but the escape message had to be advanced before overworld control returned. Resume from the fresh post-battle location. A battle may also continue through attack, faint, and EXP messages; inspect each screen rather than assuming escape succeeded.
- A suspected Potion at MtMoon1f `(20,33)` was not visibly collected after attempted interaction. Do not assume it was collected or that it blocks a route; check the live object list and movement preview.
- An earlier navigation implementation had a false battle-stop pattern while the visible state showed overworld progress. `navigate_bfs` has subsequently executed successfully and reported confirmed one-step movement, but its battle handling must still be judged against fresh visible state. Do not treat an old stop report as a current battle.
- **B2F `(5,7)` approach warning:** a recent route audit described this connector as reachable from the current component, but the attempted approach took many steps east and south, reaching approximately `(36,26)`. That movement did not establish that `(5,7)` was reached, that it leads toward Cerulean, or that it is the best objective test. Do not continue or repeat that approach based only on reachability or speculative claims that it may expose another passage. From the fresh position, inspect the live map, warp destinations, route cost, and other relevant reachable tests before choosing a target.
- The earlier B2F route toward `(5,7)` had verified moves north/east before a Geodude encounter; those moves did not prove that the target was reachable or useful. A later path attempt did report one-step movement along an eastern/lower route, but that still establishes only movement. Confirm the actual warp and its observed destination before updating the route ledger.

## Route 3 and Route 4: verified observations

- From Route4, moving south from `(8,17)` transitioned to Route3 at `(58,0)`. Pressing UP at that Route3 edge returned to Route4. This round trip is known and unproductive by itself.
- Route3’s north-edge transition at `(57,0)` returned to Route4 at `(7,17)`. This is also a known return, not onward progress by itself.
- Route3’s east-side pocket around `x=56–63`, `y=0–9` was explored. No relevant onward transition was established. Do not cycle into it or repeatedly test the same edge.
- Route4’s southern ledge at `(12,17)` was reached from `(12,16)` and transitioned to Route3 at `(62,0)`. This is another verified return connection.
- On Route4, northward tests into down-ledge tiles `(17,10)`, `(18,10)`, and `(19,10)` did not move. The western opening at `(13,10)` allowed northward movement through `(13,9)` and `(13,8)`. Do not repeat the blocked ledge tests unchanged.
- From Route4 `(18,6)`, moving UP entered MtMoon1f at `(14,35)`. This confirms the entrance and landing; it does not justify repeating the round trip.
- Route4 targets including `(11,5)`, `(12,12)`, `(18,5)`, and `(24,5)` failed or were unreachable from their respective starting positions. Treat these as position- and component-specific results.
- Several Route4 navigation calls reported partial movement or tool discrepancies. Confirm the fresh position before acting; do not restart from an old position.
- Route4’s known southern connections to Route3 are already tested. Do not repeat them without a new, concrete hypothesis.

## Skill IDs confirmed unavailable

Never call these IDs again:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `mtmoon_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`.

`navigate_bfs` previously errored with `name 'globals' is not defined`; do not use that unchanged implementation. It was subsequently updated and executed successfully, reporting verified one-step movement. Its battle-stop behavior still requires fresh-state checks and, if it contradicts visible state, code-level diagnosis.

## Memory and adaptation

- Store verified mechanics, routes, transitions, trainer encounters, and successful strategies in memory. Record what was pressed and what changed. Label hypotheses as candidates and include failed tests that disprove an assumption.
- Read relevant memory when it could change the next action. Do not reread the same memory or skill record when it cannot.
- Update or qualify memory when live evidence contradicts it. Keep verified observations separate from inference.
- After a meaningful transition or new-floor landing, update the route ledger so the next decision does not repeat an unproductive route.
- When a route is shown to be a loop or dead end, record the exact result, stop narrating new possibilities for that branch, and select a distinct relevant test.
- When a skill fails, a move is blocked, or a transition repeats, change the **test, target, or tool implementation**—not merely the wording of the reasoning.
- Use the live objective and evidence to decide the next route. Do not let uncertainty, a familiar route label, repeated movement, or mere reachability substitute for progress.
- Finish every step with a game action: use a verified navigation skill for longer same-map movement, or controlled input for dialogue, menus, transitions, and short or uncertain tests.
