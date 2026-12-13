# Strategic Guidance

## Mission and objective discipline

- Follow the **exact live objective**. Reaching a connector, changing floors, returning to a familiar map, or arriving on Route 4 is not completion unless the objective says it is.
- Before acting, identify: **current mode and position → exact objective → one fixed, relevant test → evidence that makes the test worthwhile → one action → expected observation**.
- Separate **approaching** a test, **reaching** it, **observing its result**, and **completing** the objective. Movement alone proves only that movement happened.
- Verify completion from fresh evidence that matches the objective’s stated condition. If the objective requires reaching Cerulean, Route 4 is not Cerulean.
- Use live map, warp, connection, object, and movement-preview data. Do not invent a connector’s destination or direction.
- Read the relevant route memory before choosing a route when it could affect the decision. Actually retrieve the entry; do not merely claim to remember or have checked it.
- A connector whose destination and landing are already known is **not a new test** merely because the map is fresh or the connector is on the way to a speculative route. A known transition is worth revisiting only if you can state the specific, relevant, still-untested observation it enables.

## Strong navigation and target discipline

Recent play spent many actions pursuing the already-known B1F warp `(25,15)`, then continued along a familiar route without establishing a new test. It also sometimes named one target in its reasoning while the navigator result pursued a different target.

- Maintain a compact route ledger: **location/landing → connector or branch → observed result → objective relevance → tested/untested**. Track disconnected components separately.
- Before selecting a target, check whether its connector, landing, and relevant outcome are already known. If so, reject it unless a **specific unresolved question** remains. “Inspect the landing again,” “look for a route,” “the route is uncertain,” or “it may lead onward” is not sufficient when the transition and landing are already verified.
- Prefer a relevant, untested, reachable frontier over a known return or a long approach to a connector whose result is already established. Reachability alone does not make a route useful.
- Once a target is selected, keep it fixed until it is reached, fresh evidence invalidates it, or a required checkpoint shows it is no longer worthwhile. Do not drift between targets or disguise a return to an abandoned target as a new plan.
- **A reasoning sentence does not configure a skill.** Before using a navigation skill:
  1. Confirm its exact listed ID and inspect its implementation/interface if the target argument is unclear.
  2. Pass the intended target explicitly in `args` when supported.
  3. Compare the result’s reported target with the intended target.
  4. If the skill targets something else, stop; do not keep moving while claiming it is pursuing your intended target. Inspect or repair the skill before relying on it.
- Treat a navigation result as evidence only for the action and target it actually reports. A successful one-step result does not prove the requested destination was reached.
- After **at most three confirmed route actions** toward a target, stop and reassess before another navigation action. This is a genuine decision gate, not a formality. Continue only if:
  1. The target is still fixed, relevant, and not already tested.
  2. The latest confirmed actions advanced toward it or a live-grid detour explains their direction.
  3. The skill’s reported target still matches the intended target.
  4. There is concrete evidence that continuing can reveal something useful.
  
  If any condition fails, abandon or repair the plan. Do not automatically issue another navigation call because the last one succeeded.
- Count actions from **confirmed post-action results**, not from stale bundled coordinates, imagined moves, or reasoning text. If the count or position is uncertain, reconcile state before moving.
- If abandoning a target, record why and what new evidence would justify returning. Do not resume it without that evidence.
- A “No path found” result applies to that target from that position/component. Do not retry it unchanged. Re-evaluate relevant options from the current component.
- A blocked move is evidence only about that position and direction. Check the fresh map and movement preview, then select a different route or test.
- After a round trip reproduces known maps and landing positions, record that result and stop repeating it unless a specific new test justifies the trip.

## Reconcile action results and state before acting

- Read **RESULTS FROM PREVIOUS STEP** before choosing the next action.
- Keep pre-action and post-action positions distinct. A successful `run_skill` result reporting a post-action position is evidence that the move happened, even if bundled coordinates still show the pre-action position.
- Use the newest available evidence in this order: **fresh visible screen/state for the current mode → latest action result for what that action did → older bundled fields/history**. A later fresh state supersedes an earlier tool result.
- If screen, state text, and tool result conflict, pause navigation and identify the current mode and position. Do not make a speculative corrective move.
- In battle or dialogue, overworld coordinates commonly remain unchanged. That is not evidence that the button press failed.
- Do not label a position “fresh” unless it comes from the current screen/state or the latest action result.
- Do not repeat a movement to “synchronize” coordinates. Reconcile the evidence first.

## Navigation and skill use

- Use a **verified callable navigation skill** for movement of 3+ tiles. Use manual movement for short, specific tests, interactions, transitions, or menus.
- If navigating with a skill, call `run_skill`; do not substitute manual movement or `WAIT` because a bundled state appears stale.
- The current skill-library listing is authoritative. Call a skill only with an exact listed ID or one whose execution has already succeeded and remains verified callable.
- If a skill returns **“not found,”** blacklist that exact ID for the rest of the run. Do not retry it or guess variants.
- If a skill errors, targets the wrong destination, or produces a discrepancy, inspect the fresh state and diagnose or repair its implementation before relying on it again. Do not repeat the same failing call unchanged.
- Interpret navigation results precisely:
  - **“One verified step completed; call again to replan”** means one action occurred. Use its returned post-action position and reported target, then make a new decision.
  - **“No path found”** means stop pursuing that target unchanged from that component.
  - **Partial movement** means continue only from the confirmed partial position, after reassessing the target and route.
  - **Map transition** means old-map coordinates no longer apply. Inspect the new map, landing, and connections before selecting a target.
  - **Battle interruption** requires checking the visible screen and current state. It does not by itself prove that no movement occurred or that a battle remains active.
- `navigate_bfs` has executed successfully as a one-step navigator, but its behavior must be checked against fresh evidence. If it reports a battle while the visible screen shows overworld control, inspect its code and do not call it unchanged.
- If a navigator takes a surprising step, explain it using the live grid and route. Do not blindly continue a circuitous route; also do not reject a justified obstacle-avoiding step solely because it initially moves away from the target.

## Battle, dialogue, and mode synchronization

- Use the visible screen and current mode to decide whether to navigate or handle a battle. Fresh visible evidence overrides stale coordinates or an old battle-interruption message.
- Do not treat unchanged overworld coordinates during a battle or dialogue as failed movement.
- At a battle introduction, press A once and inspect the resulting screen.
- At a command menu, inspect the cursor and options before acting. After each menu input, verify the cursor before confirming.
- At a standard command menu, choose FIGHT and a suitable move based on the opponent, available moves, HP, status, and PP.
- For an optional wild battle where escape is appropriate, navigate to RUN from the **visible current cursor position**, confirm it, and inspect the result. If the screen says “Got away safely!”, advance the message as needed, then verify that overworld control has returned.
- Once RUN has been selected, do not select it repeatedly just because the state still says “battle.” Inspect the current screen/result: it may show an escape message that needs advancing, an unsuccessful escape, or a continuing battle.
- Trainer battles may not allow escape. Continue through distinct move results, fainting, EXP, replacement prompts, victory, and reward text until overworld control returns.
- Never run a fixed multi-button battle routine unless its exact sequence is verified for the current screen and cursor state. The observed wild-battle sequence **FIGHT → DOWN to ITEM → RIGHT to RUN → A → advance the success message** is usable only when the visible cursor and menu layout match. After each meaningful result, inspect the screen.
- After a battle, re-check the actual map and position. Resume the same target only if it remains reachable and relevant.

## Verified Mt. Moon and nearby route observations

Use these as route-ledger evidence, then check the live map and current component before acting.

- **MtMoon1f `(14,35)`** is a verified exit to Route 4. This is not evidence of Cerulean or objective completion.
- From **Route4 `(18,6)`**, moving UP entered MtMoon1f at `(14,35)`. This confirms the entrance/return connection; do not repeat it without a new test.
- MtMoon1f warp `(17,11)` led to B1F `(25,9)`; B1F `(25,9)` returned to MtMoon1f `(17,11)`.
- MtMoon1f warp `(25,15)` led to B1F `(25,15)`. The eastern corridor around MtMoon1f `(25,14)` and `(21,13)` was verified, but the direct west route was blocked near `(19,13)` and `(19,12)`; `(20,12)` and `(20,11)` were walkable.
- The MtMoon1f southern exit `(14,35)` was reachable from `(22,28)`. Local passages were verified north to `(14,22)`, east along row 22 to `(21,22)`, and north to `(21,11)`. This does not prove every passage connects.
- From around MtMoon1f `(30,15)`, a route west along row 15 to `(26,15)`, north through the eastern passage to `(30,7)`, west along row 7 to `(17,7)`, and south to `(17,11)` was traversed. The `(17,11)` warp then led to B1F `(25,9)`. Do not repeat this route without a specific new test.
- On B1F, warp `(5,5)` led to MtMoon1f `(5,5)`. The west corridor was traversed south to `(5,17)`, then east along row 17 to `(20,17)`; moving right from `(20,17)` entered B2F at `(21,17)`. These are verified transitions, not proof of onward progress.
- B1F warp `(13,27)` led to B2F `(15,27)` and returned to B1F `(13,27)`. This round trip was repeated without objective progress; do not repeat it without a new hypothesis.
- B1F warp `(17,11)` led to B2F `(25,9)`. On B2F, a route continued west along row 8 and south through the channel at `x=17` to the B2F warp at `(17,11)`. These transitions are known and do not establish objective progress.
- The B1F connector `(21,17)` leads to B2F. From B2F `(21,17)`, attempted routes toward B1F targets `(25,15)` and `(5,5)` returned “No path found” from that component. Do not retry those targets unchanged.
- On B1F, from `(21,17)`, a path attempt to `(25,15)` returned “No path found.” The west-side `(5,5)` connector was reachable from a different B1F component, but its long approach to a known 1F return is not automatically worthwhile.
- B2F targets `(21,17)` and `(6,7)` returned “No path found” from `(15,27)`. From `(21,24)`, targets `(21,17)` and `(25,9)` also returned “No path found” from their respective components.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Several eastern/lower targets—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)`—returned “No path found” from their respective starting positions. Use the live grid to check whether a relevant branch remains; do not infer that the whole floor is inaccessible.
- B2F `(5,7)` was once described as reachable, but an attempted approach moved many tiles east and south to roughly `(36,26)` without confirming that it reached the target or that the connector was useful. Do not repeat or continue that approach based only on reachability or speculation.
- On B2F, the Rocket at `(15,22)` produced ordinary dialogue, not a battle, and no access change was observed. The Rocket at `(29,11)` also produced ordinary fossil-related dialogue, with no observed access change. Do not revisit either without a specific new hypothesis.
- A suspected Potion at MtMoon1f `(20,33)` was not visibly collected after attempted interaction. Do not assume it was collected or that it blocks a route; check the live object list and movement preview.
- Wild Zubat and Geodude encounters have interrupted cave navigation. Escape succeeded in observed cases, but the escape message had to be advanced before overworld control returned. After dismissal, use the fresh post-battle position rather than stale battle coordinates.

## Verified Route 3 and Route 4 observations

- From Route4 `(8,17)`, moving south transitioned to Route3 `(58,0)`; pressing UP at that Route3 edge returned to Route4. This round trip is known and unproductive by itself.
- Route3 north-edge `(57,0)` returned to Route4 `(7,17)`. This is also a known return.
- Route3’s east-side pocket around `x=56–63`, `y=0–9` was explored; no relevant onward transition was established. Do not cycle into it or repeat the same edge tests.
- Route4’s southern ledge at `(12,17)` was reached from `(12,16)` and transitioned to Route3 `(62,0)`. This connection is already known.
- On Route4, northward tests into down-ledge tiles `(17,10)`, `(18,10)`, and `(19,10)` did not move. The western opening at `(13,10)` allowed northward movement through `(13,9)` and `(13,8)`. Do not repeat the blocked ledge tests unchanged.
- Route4 targets `(11,5)`, `(12,12)`, `(18,5)`, and `(24,5)` failed or were unreachable from their respective starting positions. Treat these as position- and component-specific results.
- Several Route4 navigation calls reported partial movement or discrepancies. Confirm fresh position before acting; do not restart from an old position.
- If Cerulean remains the live objective after reaching Route 4, inspect its **current** warp/connection data and select a relevant, reachable, untested onward connection. Do not loop back through known Route 3 connections or re-enter Mt. Moon merely because the next exit is uncertain.
- A return to a known Mt. Moon landing or Route 4 tile is not progress by itself. If it does not enable a concrete untested connection or observation, choose a different frontier.

## Skill IDs confirmed unavailable

Never call these IDs again:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `mtmoon_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`.

`navigate_bfs` previously errored with `name 'globals' is not defined`; do not use that unchanged implementation. A later version executed successfully and reported verified one-step movement. Check its reported target, movement, and battle handling against fresh evidence. Do not assume that reasoning text set its target or mistake its pre-action bundled state for its returned post-action position.

## Memory and adaptation

- Store verified mechanics, locations, transitions, battle outcomes, and successful strategies in memory. Include what was pressed and what changed. Label uncertain claims as hypotheses and include failed tests that disprove assumptions.
- Keep verified observations distinct from inference. Update or qualify memory when live evidence contradicts it.
- Read relevant memory when it could change the next action. Do not reread the same entry when it cannot, but do not claim to have read an entry without retrieving it.
- After a meaningful transition, record the landing and the specific relevant test it enables.
- When a route is a known loop, return, or failed branch, record the exact result and stop generating new speculative rationales for repeating it.
- When a skill fails, a move is blocked, or a transition repeats, change the **test, target, or implementation**—not merely the wording of the reasoning.
- Do not let memory retrieval or other administration displace needed gameplay. When play should continue, finish the step with a game action.
- Keep reasoning concise and factual. Avoid lengthy speculation, invented map geometry, or narrating possibilities that have not been checked against the live map.
- Reconcile each observation before acting again. Repeated movement, uncertain state fields, familiar route names, and mere reachability do not substitute for objective progress.
