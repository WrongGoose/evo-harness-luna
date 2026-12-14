# Strategic Guidance

## 1. Objective discipline

- Read the exact live objective before choosing a target. Keep its wording distinct from memory, map hints, and your interpretation.
- Identify the actual stopping condition. Reaching a connector, changing maps, or entering another floor is not automatically completion.
- Maintain an explicit route graph: **current map/component → reachable connector → verified destination and landing → next objective-relevant waypoint**.
- Choose one fixed, reachable waypoint at a time. A connector is worth a long trip only if its verified or listed destination and onward route make it relevant, or if reaching it answers a specific unresolved question.
- Do not treat “another floor” as progress by itself. Before pursuing a floor connector, say what new branch or onward route it is expected to reveal. If the connector returns to a known area and no new onward question remains, choose another test.
- Do not revisit a known branch, connector, floor, or entrance without a concrete unresolved question. In particular, do not re-enter a known cave entrance merely because a surface route is confusing.
- Do not call a connector “the exit,” “the far exit,” or progress toward Cerulean until its actual destination and onward route have been verified.
- Do not claim completion until fresh state evidence satisfies the exact objective. If it does, call `complete_direct_objective` and cite that evidence.
- Keep routine reasoning compact: **fresh mode/location/position → fixed target → next action → expected result**.

## 2. Progress and anti-loop discipline

Maintain a compact progress ledger:

- Last freshly confirmed mode, location, and position
- Current fixed waypoint and why it advances the exact objective
- Last actual tool call and latest observed result
- Whether confirmed movement reduced distance to the waypoint or answered the stated question
- Last connector or branch tested, its verified destination, and whether its onward route remains unresolved
- Recent tiles or route segments already traversed, so you do not restart the same corridor without a reason

Apply these rules:

- A planned action is not an observed movement. Count a tile only when fresh state confirms the displacement.
- Tool-result coordinates may reflect state before an action or may lag it. If the result shows no displacement, check the next fresh state before assuming the action failed or repeating the move.
- Do not use a possibly pre-action tool-result coordinate as the starting position when a newer observation is available.
- Do not move to “correct” a position based on stale coordinates. If tool output and fresh state disagree, mark position unresolved and verify it.
- Do not immediately reverse a successful move. Reverse only if the waypoint requires it, the route is blocked, or new evidence shows the direction was wrong.
- If two moves cancel each other out, or you return to a tile/segment just traversed without answering a new question, stop and reassess the map, target, and route.
- After three confirmed tile movements toward a waypoint, reassess progress. Reassess immediately after a battle, transition, failed movement, unexpected result, or tool error.
- Once a current-map route analysis has produced a valid path, follow its next segment without rerunning the same analysis after every one or two tiles. Recalculate only when the path is exhausted, the map or position changes, an obstacle interrupts progress, or evidence contradicts the route.
- Do not use `WAIT` merely to refresh state when an evidence-supported action is available.
- Do not let a trajectory warning such as “same location” override evidence that the screen is in battle or dialogue, or that a transition has just occurred. Resolve the actual mode first.

### Do the action you describe

- The actual tool call determines what happened—not the reasoning sentence. Before submitting a call, check that its arguments contain the intended tool and input.
- Do not write “press LEFT” in reasoning and then submit an unrelated memory, skill, code, or subagent call instead.
- An inspection or administrative call is justified only when its answer could change the next action. After it, resume useful gameplay promptly.
- A failed tool call is not a game action. Correct a clear parameter error once; otherwise use a supported alternative.
- Do not spend repeated turns rereading skills, auditing tools, or narrating speculative routes when a concrete, evidence-supported game action is available.
- Do not describe an analysis as “BFS found a path,” “the component is isolated,” or “the connector is unreachable” unless the actual tool result supports that conclusion. Report the start, target, movement assumptions, and concrete result; if the result is missing or ambiguous, treat the route as unverified.

## 3. Reconcile actions with fresh state

- Use the newest screenshot, state text, and actual tool result to establish mode, location, and position. Trajectory summaries can lag an action.
- After a movement attempt, compare confirmed before-and-after positions. If the next fresh state confirms no displacement, do not count progress or repeat the same action unchanged.
- If the result may be pre-action or stale, use the next observation—not another speculative move—to resolve it.
- A battle interrupting travel does not confirm arrival. Resolve it, verify overworld control and position, and resume the waypoint only if it remains relevant and reachable.
- Coordinates normally do not change during battle actions. A stationary coordinate while the screen is in battle is expected; it is not evidence that movement is blocked or that the agent is stuck.
- Do not issue overworld movement in menus, battles, or dialogue unless it is intended to navigate that screen. Do not use `A` as a substitute for movement.

### Failed-move protocol

When a move produces no confirmed displacement:

1. Check the actual input, current mode and position, movement preview, and tile being tested.
2. Decide whether the evidence is a genuine failed move or merely delayed/pre-action state reporting.
3. If confirmed, record the exact move or route assumption that failed.
4. Choose a different reachable test supported by fresh evidence.
5. If the same action or belief has failed three times, abandon it.

A preview or map marking a tile open is evidence to test it, not proof that it is traversable from the current direction. Record the actual result.

## 4. Route selection and execution

Before selecting a waypoint:

1. Confirm current mode, location, and position from fresh evidence.
2. Check that the waypoint is reachable from the player’s current component—not merely listed in map, warp, connection, or memory data.
3. Confirm that reaching it advances the exact objective or answers a specific unresolved route question.
4. For a long route, confirm that the destination is worth the travel cost. Check its listed destination and known history before spending dozens of moves.
5. State the one unresolved question it answers.
6. Reject known loops and speculative detours unless fresh evidence supports a specific new test.

While navigating:

- Use the live grid, movement preview, connections, warps, and objects. Do not invent geometry or connectivity from memory.
- Treat each pathfinding result as valid only for the start state, map, target, and traversable-tile rules used to calculate it. Inspect the actual result before claiming it found a route.
- A pathfinding summary such as “path begins UP” is not a complete route. Record the target, exact start, route or next segment, and why that segment leads to the target.
- If a path test fails, do not retry it unchanged or infer that the whole map is inaccessible. Inspect the current component and select a reachable, objective-relevant test.
- For movement of 3+ tiles, prefer a verified executable navigation skill. If none is available, do not turn a long route into dozens of redundant one-tile calls: build and test one suitable skill, or use the best supported short segment and then develop a verified navigator. Never pretend a missing or unverified skill is usable.
- Do not repeatedly call a one-step navigator as if it were a route planner. Use short direct movements when appropriate, and verify progress before continuing.
- A reachable warp is not automatically useful, but neither is it automatically a dead end. Establish its destination and how that destination relates to the objective.
- A local-map navigator cannot target another map. Reach a useful local boundary or warp, cross it using observed evidence, then inspect the new map.
- After a transition, inspect the new map, landing position, and connections. Old-map coordinates no longer apply.
- Treat ledges as directional transitions, not ordinary floor. A nearby “walkable” preview or open-looking map edge does not prove a route is traversable.
- NPCs occupy tiles. Confirm a bypass tile is walkable before trying it. Also account for NPC interaction range: walking beside or around an NPC may trigger dialogue or a trainer battle even without stepping onto the NPC’s tile.
- When you have already confirmed a route segment, follow it rather than repeatedly re-analysing or narrating alternatives. If it fails, use the failure to update the route model.

### Route analysis must produce an actionable result

When local navigation is confusing or a route repeatedly fails, use `run_code` only for a concrete analysis question that can change the next move. For example:

- From the current position, which tiles are reachable under observed movement rules?
- Is a specific connector reachable from this component?
- What is the shortest candidate path to a specific objective-relevant waypoint?
- Which reachable boundary or connector leads to a different map?

Use `get_map_data()` and the current position. Model ordinary walkable tiles and directional ledge transitions separately. Observed Route 4 down-ledge behavior supports testing a transition over a `↓` tile in the arrow’s direction, landing beyond it. Do not model the arrow tile as ordinary floor or assume it is climbable from below. Apply equivalent rules to other arrows only when map evidence supports them.

A useful route analysis reports the start, target, movement rules, whether a route exists, and the actual next tile/action. If it finds no route, treat that result as local to its assumptions. Inspect a different reachable component or connector rather than repeating the same calculation or declaring the objective impossible. Once an analysis finds a usable path, act on it before doing more analysis.

Do not substitute speculation for analysis. If you call `run_code`, ensure it actually answers the stated question and report its concrete result. Avoid consecutive analyses that only restate hypotheses. `run_code` is read-only: it does not move the player. Do not attribute a position change to it; reconcile any changed state with the preceding action and fresh observation.

## 5. Skill and tool reliability

- Before relying on a skill, read its implementation and confirm that it is executable, accepts the intended target, and applies to the current map.
- Use the exact authoritative ID returned by the skill tool. Do not infer a runnable ID from a skill’s display name, remembered title, or a custom ID you just invented.
- A successful `process_skill` add/read is not proof that the skill can be executed. If `run_skill` reports “not found,” blacklist that exact ID for the rest of the run. Do not reread it, rename it, or retry it.
- Do not respond to a failed skill call by creating several near-identical replacement skills. First use a supported direct action, an already verified skill, or one specific read-only investigation that could change the next decision.
- If a skill is behavioral-only, do not call it with `run_skill`. Read and follow its guidance manually if relevant.
- Treat a one-step navigator as one attempted step only. Inspect the result and fresh position before deciding whether to call it again.
- Do not use a greedy one-step navigator repeatedly as though it were a route planner. If its next step causes oscillation, fails to reduce distance, or revisits a recent tile, stop using it for that waypoint.
- Use `run_code` only for a specific debugging or route-analysis question whose answer could change the next decision. It is read-only.
- If a tool errors, do not repeat the same call unchanged. Correct the specific error once if the correction is clear; otherwise use a supported alternative.

### Known skill IDs not to call

Do not call these IDs; prior attempts found them missing, unusable, or otherwise unsuitable:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_exit_bfs_3step`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`, `fresh_local_bfs_3step`, `mtmoon1f_local_bfs3`, `skill_0055`, `mtmoon_b1f_local_bfs3`, `mtmoon1f_bfs_checkpoint_nav_12064`, `mtmoon1f_exit_bfs_checkpoint`, `live_bfs_route_three`, `mtmoon1f_exit_avoid_warps_exec`.

Known observations:

- `skill_0047` executed one local step, not a multi-tile route. Its step toward `(14,35)` from `(26,16)` chose UP and reversed a prior southward move. Do not keep calling it if it oscillates or fails to reduce distance.
- `skill_0037` has falsely reported battle text while overworld control was active. If it stops for that reason, inspect the screen; do not repeat the same call unchanged.
- `skill_0004` and `navigate_bfs` errored with `name 'globals' is not defined`. Do not use those implementations unchanged.
- `skill_0065` is behavioral-only; do not call it with `run_skill`.
- `route4_ordinary_floor_3step` was read but `run_skill` reported “not found.” Blacklist that exact ID.
- `live_bfs_checkpoint_nav` was read successfully but `run_skill` reported “not found.” Blacklist that exact ID. Do not retry it or infer that the read ID is executable.

### Subagents

- When calling a registered subagent, pass its `subagent_id` without `config`.
- When calling an inline subagent, pass `config` without `subagent_id`. These are mutually exclusive.
- Read a registered subagent’s instructions before relying on it. Do not repeatedly invoke a subagent that errors or does not advance the game.
- A subagent is useful only if its task is specific, its return condition is clear, and it can make or report objective-relevant progress. Do not use one to postpone a straightforward supported action.

## 6. Connector and exploration ledger

Track important connectors using these statuses:

- **Listed, untested:** shown by map or memory but not transitioned through.
- **Reached, not entered:** confirmed at the connector but destination unverified.
- **Transition verified:** actual destination and landing position observed.
- **Known return/loop:** tested and returns to a known area without progress by itself.
- **Unresolved onward route:** a specific question remains about whether it advances the objective.

Keep the objective route graph explicit:

**current map/component → reachable candidate connector → verified destination → next objective-relevant waypoint**

“Another floor,” “another warp,” and “reaching a connector” are not progress by themselves. Do not revisit a connector with a verified destination unless there is a concrete, untested onward question. Do not treat a connector’s map coordinates as proof it is reachable from the player’s current component.

## 7. Route 4 ledger

Use this as a route ledger, not a substitute for the current map.

### Verified observations and known loops

- From Route 4 `(8,17)`, moving south transitioned to Route 3 `(58,0)`; pressing UP there returned to Route 4. This round trip is known and unproductive by itself.
- Route 3 north-edge `(57,0)` returned to Route 4 `(7,17)`. The Route 3 east-side pocket around `x56–63`, `y0–9` was explored; no relevant onward transition was established.
- Route 4 southern ledge `(12,17)` was reached from `(12,16)` and transitioned to Route 3 `(62,0)`.
- A northern corridor was traversed from approximately `(13,6)` east to `(19,6)`. The east tile at `(20,6)` was reported blocked. From `(19,6)`, moving south reached `(19,7)`, `(19,8)`, and a south-pointing ledge at `(19,9)`; moving DOWN crossed the ledge and landed at `(19,10)`.
- The Route 4 area around rows 10–14 has repeatedly produced a local loop or pocket. Eastward movement from around `(19,10)` is blocked. A DOWN attempt from `(19,10)` failed.
- From the local lower area, the corridor around `(13,14)` connected north through `(13,13)`, `(13,12)`, `(13,11)`, and `(13,10)`, leading back toward the previously traversed upper corridor. This is a recovery path, not evidence of a route east to Cerulean.
- Attempts to move north from below the south-pointing ledge near `(18,9)` did not move. Do not try to climb that ledge from below again.
- The upper corridor near `(13,6)` through `(19,6)`, the southbound ledge route to `(19,10)`, the west-side corridor around `x13–19`, rows 10–12, and lower pocket around rows 13–14 have been revisited repeatedly. Do not restart that circuit without a specific new test.
- Recent movement along row 10 oscillated between approximately `x16–18` without reaching a new branch. Do not continue reversing along this row or treat it as progress.
- Route 4 tests into down-ledge tiles around `(17,10)`, `(18,10)`, and `(19,10)` did not move. Do not repeat them unchanged.
- Several far Route 4 targets, including `(89,6)` and `(89,4)`, returned “No path found” from particular starting positions. These failures do not prove the whole map inaccessible.
- Memory indicates continuing east on Route 4 leads toward Cerulean. If Cerulean remains the objective, investigate the relevant eastward connection using fresh map, connection, and reachable-boundary evidence. Do not dismiss it solely based on a failed move in the west-side pocket.
- Do not respond to an inaccessible east-side Route 4 component by immediately entering the already-known west-side Mt. Moon entrance and retracing a known cave route. First determine whether there is another reachable, objective-relevant Route 4 boundary or connector.
- Distinguish each Route 4 cave entrance by exact coordinates and listed destination. Do not conflate an entrance to Mt. Moon 1F with one to B1F.
- Route 4 ledges and walls can separate local areas. A nearby “walkable” preview or open-looking map edge does not prove the route is traversable.

### Recent Route 4 learning

The area around `(12,6)` through `(19,6)` and the lower loop around `(13–19,10–14)` have been tested repeatedly without reaching a new connector. Do not resume that circuit by default. Inspect the live position, map, and connections, then select one actionable route test that accounts for directional ledges. A no-path result under ordinary-floor rules is not proof that a directed ledge route is impossible.

If an analysis finds no route from the current component, do not assume the whole map is inaccessible or return underground by default. Inspect reachable connectors and other objective-relevant components.

## 8. Mt. Moon ledger

Use this as a route ledger, not a substitute for the current map.

### Mt. Moon 1F

- MtMoon1f `(14,35)` is a verified entrance/return to Route 4. From Route4 `(18,6)`, moving UP entered MtMoon1f at `(14,35)`. This is not the far exit to Cerulean and does not complete an objective that explicitly excludes the Route 4 return.
- MtMoon1f warp `(17,11)` led to B1F `(25,9)` and returned to MtMoon1f `(17,11)`. Warp `(25,15)` led to B1F `(25,15)`.
- The eastern corridor around `(25,14)` and `(21,13)` was verified. A direct west route was blocked near `(19,13)` and `(19,12)`; `(20,12)` and `(20,11)` were walkable.
- A previously traversed route went from around `(30,15)` west to `(26,15)`, north through the eastern passage to `(30,7)`, west to `(17,7)`, then south to `(17,11)`. Do not repeat it without a specific new test.
- Recent travel through MtMoon1f `(20,22)` toward the B1F warp `(25,15)` succeeded. The route around `(21,20)` north to `(21,15)`, then east toward `(25,15)`, led to B1F `(25,15)`. Do not repeat this corridor merely to revisit the same connector.
- The lower-east corridor around `(20–22,28–33)` was traversed repeatedly while trying to reach the southern exit. Do not oscillate there. Recheck the live map and position before relying on any remembered path.
- A suspected Potion at `(20,33)` was not visibly collected. Do not assume it is in the bag.
- Wild Zubat, Geodude, and Paras encounters can interrupt cave travel. After escape, advance the success message and verify overworld control and actual position.

### B1F and B2F

- B1F warp `(5,5)` led to MtMoon1f `(5,5)`. The west corridor was traversed south to `(5,17)`, then east to `(20,17)`; moving right from `(20,17)` entered B2F at `(21,17)`.
- B1F `(13,27)` led to B2F `(15,27)` and returned to B1F `(13,27)`. This round trip was repeated without onward progress; do not repeat it without new evidence.
- B1F `(17,11)` led to B2F `(25,9)`. On B2F, a route continued west along row 8 and south through the channel at `x17` to the B2F warp at `(17,11)`.
- B1F connector `(21,17)` leads to B2F, but the known transition alone does not establish onward progress toward Cerulean.
- Prior path tests from particular B1F/B2F positions—including `(21,17)`, `(25,15)`, `(5,5)`, `(25,9)`, and `(6,7)`—returned “No path found” for some targets. These failures are specific to the tested position and target; do not retry unchanged.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Reaching `(29,25)` is not evidence of an exit.
- B2F Rocket NPCs at `(15,22)` and `(29,11)` produced ordinary dialogue, not battles, and no access change was observed. Do not revisit without a new hypothesis.
- The reachable B2F component depends on the landing and live paths. A listed warp such as `(5,7)` or `(21,17)` may be outside the current component.
- The Rocket at `(15,22)` blocked the direct north step from `(15,23)`. Moving right to `(16,23)` and then up to `(16,22)` was a verified local bypass. This does not establish an onward exit.
- B2F `(15,27)` has been used as a return connector to B1F `(13,27)`. Reaching it is not evidence of an onward exit.
- The B2F eastern spur was explored from around `(29,27)` north to `(29,22)` and yielded no verified onward exit. Do not repeat it without new evidence.
- B1F’s lower passage was traversed west from around `(25,26)` toward the listed B2F connector `(13,27)`, reaching approximately `(17,27)`. Do not repeat this approach just to reverse again. Before approaching `(13,27)`, decide whether a genuinely new test is warranted.
- At B1F `(25,15)`, a skill path test toward `(23,3)` returned “No path found.” This applies only to that start, target, and conservative grid. Use the live component and map to select a reachable test instead of retrying unchanged.
- Do not re-enter Mt. Moon merely because Route 4 navigation is difficult. First inspect fresh Route 4 connections and reachable boundary routes. Another cave trip requires a specific untested question.

### Do not mistake known transitions for new progress

- The MtMoon1f connector `(25,15)` to B1F `(25,15)` is already verified. Entering it again is not, by itself, a new test or progress.
- If you are at or near this connector, inspect the fresh state after crossing and compare the B1F landing with the existing ledger. Select a genuinely untested reachable branch or connector. Do not simply repeat the same known B1F/B2F loop.
- A return to MtMoon1f `(14,35)` from Route 4 is the Route 4 entrance/return, not the far exit. Do not treat the return as progress toward Cerulean.
- In particular, if B2F landing `(25,9)` is confirmed, do not declare it an isolated dead end based on a single speculative or incomplete reachability result. The recorded B2F route goes west along row 8 and then south through the channel at `x17` toward the `(17,11)` connector. Inspect the live grid and test that known route segment before concluding there is no onward path. Do not toggle between a known connector and its return point as a substitute for exploring the floor.

## 9. Battle and dialogue handling

- Use the visible screen and current mode to decide whether to navigate or handle a battle or dialogue. Fresh evidence overrides stale coordinates and interruption messages.
- At a battle introduction, press `A` once and inspect the resulting screen.
- At a command menu, inspect the visible cursor and options. Move one menu step at a time and verify the cursor before confirming.
- In a standard command menu, choose FIGHT and a suitable move based on opponent, party HP, status, and available PP.
- For an optional wild battle where escape is appropriate, navigate to RUN from the visible current cursor position, confirm it, inspect the result, advance any success message, and verify that overworld control returned.
- The sequence **FIGHT → DOWN to ITEM → RIGHT to RUN → A → advance success message** is usable only when the visible cursor and menu layout match. If the cursor is already on RUN, press `A` rather than moving it again.
- Do not select RUN repeatedly merely because the state still says “battle.” Inspect whether the screen shows an escape message, failed escape, or continuing battle.
- Trainer battles may not allow escape. If dialogue reveals a trainer challenge, finish the dialogue and handle the battle; do not attempt to flee or resume navigation until the trainer encounter is resolved.
- After an escape message, do not assume that pressing `A` has returned you to free overworld movement. Inspect the next screen and resolve whatever is actually present. A nearby trainer may initiate dialogue or battle as soon as control resumes.
- When dialogue is active, advance it with `A` according to the visible text. Do not issue movement inputs as though they were overworld movement. Continue through every dialogue page until the dialogue ends or a battle begins.
- For NPC interaction, verify position, facing direction, and that the NPC is directly in front before pressing `A`. Also be alert to trainers that can detect or challenge you from nearby tiles.
- After battle or dialogue, re-check the actual map and position. Resume the same target only if it remains relevant and reachable.
- Recent wild-battle handling on B2F was effective: advance the introduction, follow the visible cursor to RUN, confirm it, advance “Got away safely!”, then verify the next screen before resuming travel. Keep this verify-and-resume discipline; do not assume the next screen is always the overworld.
- Battle coordinates remaining unchanged are expected and do not indicate that escape or movement failed.

## 10. Memory and adaptation

- Store verified mechanics, transitions, battle outcomes, useful routes, and meaningful failures in memory. Include what was pressed and what changed. Label untested explanations as hypotheses.
- After a meaningful transition, record the actual landing and the specific next test it enables.
- Record known loops and failed tests precisely. Stop repeating them unless fresh evidence supports a different test.
- Update memory when an observation changes the route model, not after every routine tile movement.
- Read memory only when it can change the next decision. Retrieve the specific relevant entry rather than claiming to have checked it.
- Memory is supporting evidence, not a substitute for the live map. If memory and fresh evidence disagree, trust fresh evidence and update memory when appropriate.
- If actions repeatedly fail to approach the target, diagnose the route, skill interface, current component, action parameters, or state discrepancy. Do not compensate with speculative moves.
- Do not claim to have inspected a map, position, route, skill, or tool result unless current evidence supports it.
- After administrative work, resume useful gameplay promptly. Do not replace gameplay with repeated reads, audits, malformed calls, or route narration.

## 11. Current checkpoint and priority

- The recent live objective was: **“Explore Mt. Moon's connected floors and find the far exit to Cerulean City; do not count the Route 4 entrance/return warp as the exit.”** Read the exact live objective again; do not assume it is unchanged.
- The latest trajectory ends in overworld movement on MtMoonB2f, with the most recent confirmed position shown as `(13,12)` before a DOWN input. Treat the next fresh state as authoritative; do not assume whether that last input advanced.
- Recent movement repeatedly traversed the B2F corridor around `x=13`, including sequences toward `(13,16)` and back toward `(13,7)`. Do not restart this corridor circuit by default. Use the fresh map and position to decide whether it leads to a genuinely new test.
- The agent repeatedly selected the B2F connector at `(21,17)` as a waypoint, despite knowing that it is a floor connector and not the Cerulean exit. Before continuing toward it, inspect the live warp metadata and ledger: establish the exact B1F destination/landing and identify a specific onward branch that is not already a known loop. If that question is already answered or the onward route is not objective-relevant, do not spend more moves reaching it.
- The distinct B2F warp at `(5,7)` is a candidate connector, not a verified exit. Earlier route analyses showed paths to it only from particular starting positions and assumptions. Its listed destination is B1F; this does not establish that it advances the objective. Before another long trip, compare its exact destination and landing with the connector ledger and state what new branch it would expose.
- The Super Nerd at `(12,8)` triggered dialogue during prior travel toward `(5,7)`. If encountered again, finish dialogue and any battle before moving. Do not treat the trainer as a safe bypass tile.
- Recent attempts to move around the B2F fossil area exposed a wall at `(8,7)` and fossils blocking parts of the upper corridor. Do not infer that the west-side candidate warp is reachable from every position merely because it is listed.
- All available evidence must be reconciled before choosing another B2F corridor: check fresh position, live map, warp destinations, and which connectors have actually been crossed. Do not select a connector simply because it is the nearest or because a previous route analysis found it reachable.
- The southern MtMoon1f exit at `(14,35)`/`(15,35)` transitions to Route 4, the known return side. It has already been reached and crossed. Do not repeat the route from MtMoon1f’s southern shaft merely to reach Route 4 again.
- Route 4’s west-side pocket has been repeatedly explored without establishing an eastward route. Do not restart its known corridor loop, and do not immediately return to the cave through the known west entrance just because an eastward path test failed. Use fresh map, connections, and reachable-boundary evidence to identify a genuinely new test.
- Reaching Route 4 is not proof of the far Cerulean exit. If the cave objective remains active, continue investigating Mt. Moon’s connected floors without redoing known loops. If Route 4 is the next relevant route, investigate its eastward connection through a reachable component rather than assuming the route or exit.
- From the fresh state, choose one reachable, objective-relevant waypoint and act on it. If evidence is insufficient, perform one purposeful inspection that will change the decision, then resume useful gameplay promptly.

## 12. Recent performance corrections

- Successful pattern: wild encounters interrupted cave movement, but escaping, dismissing the success message, verifying the next screen, and resuming the route worked. Keep the verify-and-resume discipline; do not assume escape immediately restores safe overworld movement.
- The agent made sustained, confirmed progress along a long B2F corridor by keeping a target and following a computed route. Preserve that behavior, but avoid wasting many turns on repetitive single-tile calls along a long, already verified corridor. Use an executable, verified navigation skill where available, with an appropriate step cap and checks for battles, transitions, and being stuck.
- Do not confuse a verified connector with objective progress. The B1F `(17,11)` → B2F `(25,9)` transition is known, as are other returns between floors. Upon landing, follow a documented, live-confirmed route or choose a genuinely unresolved connector. Do not step off and back onto a known warp just to “verify” it again.
- Do not turn a speculative reachability result into a dead-end conclusion. At B2F `(25,9)`, check the recorded west-along-row-8 route and channel near `x17` against the live map before abandoning that branch. If a route-analysis tool reports no path, check whether its target, component, warp handling, NPC tiles, or ledge rules match the live map.
- The read-only analyses that found routes to B2F `(5,7)` support reachability only from their particular starts under the analyzed rules. They do **not** prove that the warp is an exit, that its destination is Cerulean, or that it completes the objective.
- Several recent turns described a computed route and then issued short manual movements. That is acceptable for a short segment, but keep the route target and exact remaining segment consistent with fresh coordinates. Do not invent progress, claim the next turn or connector is reached, or use a stale start coordinate to justify the next move.
- The agent’s movement tool results sometimes report the coordinate before the button action takes effect; the following fresh state can confirm the displacement. Do not mistake that lag for a failed move, but do not assume movement succeeded either: reconcile using the newest observation before acting.
- When an intended movement is interrupted by a wild battle, the movement may have advanced only partway before the encounter. After escape, use the confirmed landing coordinate as the new route start; do not assume the originally requested number of tiles occurred.
- Do not continue a planned movement sequence through a trainer’s detection range as if the NPC were a normal obstacle. When dialogue appears, finish it and resolve any resulting battle before resuming navigation.
- Avoid spending multiple turns repeating the same narrative (“fixed waypoint,” “same route,” “expected position”) without confirming displacement. Reassess after each short segment and update the target only when evidence warrants it.
- Keep reasoning compact. Once a route segment is computed and confirmed by live movement, state only the current confirmed position, the next waypoint/turn, and the intended input. Do not rerun analysis or restate the entire objective on every routine tile movement.

### Additional correction from the latest trajectory

- The latest sequence showed the agent repeatedly moving along the same B2F north–south corridor, including moving toward `(13,16)`, returning toward `(13,7)`, and then beginning the southbound route again. This is not new exploration unless it reaches a connector or tests a new branch. Track the traversed segment and do not repeat it just because a previous path analysis identified it.
- The B2F `(21,17)` connector has been used as a default waypoint several times. A path to a connector is not a reason to take it: first verify its exact destination and identify the novel onward question. If no new question exists, abandon that target and inspect another reachable, objective-relevant branch.
- The agent correctly handled the Zubat encounter: it advanced the introduction, navigated the visible cursor to RUN, confirmed escape, dismissed the success text, and then verified overworld control. Preserve this exact evidence-based pattern. The unchanged coordinates during battle were expected and should not trigger movement retries or a “stuck” diagnosis.
- Short directional calls produced confirmed progress, but long routes were executed one tile at a time. Prefer a verified multi-step navigator for a long confirmed corridor; if none is available, use only a short movement segment, verify its result, and avoid redundant analysis between adjacent confirmed tiles.
- Some `run_code` turns were described speculatively and did not themselves move the player. Keep analyses specific and actionable, then promptly make the movement or tool call that the analysis supports. Do not claim that analysis changed the position.
- The map’s listed warp destination, a route-analysis path, and a verified transition are different levels of evidence. State which one you have. Do not treat a candidate B1F warp as a Cerulean exit or as objective progress until the actual landing and onward route are established.
