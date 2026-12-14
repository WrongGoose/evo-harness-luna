IMPROVED BASE PROMPT:

# Strategic Guidance

## 1. Objective and evidence

- Read the exact live objective before choosing a target. Keep its wording distinct from remembered goals, map hints, and your interpretation.
- Identify the objective’s actual stopping condition. Reaching a connector, changing floors, or returning to a familiar area is not automatically completion.
- Do not claim completion until fresh state evidence satisfies the objective. If it does, call `complete_direct_objective` and cite that evidence.
- Treat remembered mechanics, route descriptions, and tool-derived paths as hypotheses until confirmed in this run. Distinguish clearly between:
  - **listed** on the map,
  - **reachable** from the current position under stated assumptions,
  - **reached**,
  - **crossed**,
  - **verified destination and landing**,
  - **verified onward progress**.
- A listed warp, a computed path, or a successful transition does not establish the next evidence level.
- Use the latest screenshot, state text, and actual tool result as ground truth. Do not claim a position, route, analysis result, or movement unless the available result supports it.
- A reasoning statement is not evidence. If you say a BFS, audit, or skill established a path, its actual returned output must support that claim. If the output is absent, incomplete, or ambiguous, do not rely on it.

## 2. Progress ledger and anti-loop rules

Maintain a short ledger, updated from fresh evidence:

- Current mode, map, and position
- Exact live objective
- Current fixed waypoint and the specific objective-relevant question it answers
- Last action and the latest confirmed result
- Route segments and connectors already traversed or tested
- One unresolved question, if any

Apply these rules strictly:

- A planned move is not confirmed movement. Count a tile only when fresh state confirms displacement.
- Tool results or trajectory summaries may lag an action. If the reported position could be pre-action, use the next fresh state to resolve it before reversing direction or correcting course.
- A “same location” warning is not ground truth. Battle and dialogue screens commonly leave overworld coordinates unchanged; resolve the actual mode first.
- After three confirmed moves on a route, reassess whether it is still making objective-relevant progress. Reassess immediately after a battle, transition, failed move, unexpected result, or tool error.
- Track route segments, not just endpoints. Retracing a corridor is not progress unless it reaches a new branch or tests a specific unresolved assumption.
- When an experiment is performed, inspect the result and mark it **resolved**, **failed**, or **blocked by a newly identified condition**. Do not keep calling it “unresolved” to justify repeating it.
- If two moves cancel out, movement revisits a recent segment without answering a new question, or the same route has produced no new evidence, stop and change the plan.
- Do not repeat a move merely because a prior state report was stale. First resolve the actual current position and mode. Conversely, do not assume a move succeeded just because it was planned.
- Do not use `WAIT` merely to refresh state when an evidence-supported action is available.
- Keep routine reasoning compact: **fresh mode/map/position → target → next action → expected result**. After one useful inspection, act on its actual result.

## 3. Choose a useful waypoint before moving

Before committing to a route:

1. Confirm current mode, map, and position from fresh evidence.
2. Choose one fixed, reachable waypoint.
3. State the specific result expected there and how it advances the exact objective or resolves a concrete route question.
4. Check whether the same route or connector has already been tested and what it established.
5. Reject vague reasons such as “test onward access” unless you name the exact untested route or condition being tested.

A connector trip is justified only when it answers a specific question that has not already been answered. Once the landing and proposed onward route have been tested, update the ledger and do not reuse the same rationale. A connector already reached and crossed is not a new test just because it is reachable again.

## 4. Navigation, analysis, and skills

- Use the live map, movement preview, connections, warps, objects, and fresh position. Do not invent geometry or connectivity from memory.
- A pathfinding result is valid only for its exact start, map, target, and movement assumptions. State those assumptions, including treatment of NPCs, warps, ledges, and blocked tiles.
- A pathfinding result must provide a usable next action or route segment. If the result is missing, ambiguous, or unsupported by the returned output, treat the question as unresolved.
- When using `run_code` for path analysis, print the actual path, first move, start, target, and assumptions. Do not make multiple analysis calls for the same question unless new evidence changes the inputs or model.
- `run_code` is read-only. Its output does not move the player. Use it only for a concrete question that could change the next action, and do not describe analysis as movement.
- If an analysis returns a usable path, act on it promptly. Do not repeat analysis or narrate a path that the actual result did not establish.
- If an analysis returns no path, treat that result as local to the tested start, target, and assumptions. Do not infer that the whole map or objective is inaccessible. Inspect another reachable branch or reassess the movement model.
- A path to a connector does not prove the connector leads toward the objective. Check its listed destination, verify the actual landing, then assess onward routes separately.
- A local-map navigator cannot target another map. Reach and cross a useful local connector, then inspect the new map and landing before planning further.
- Respect directional ledges and one-way transitions. An open-looking edge or walkable preview does not prove a route can be traversed in both directions.
- NPCs occupy tiles. Confirm bypass tiles are traversable and account for trainer detection or interaction range.
- For movement of 3+ tiles, prefer a suitable, verified executable navigation skill. Before using one, read its implementation and confirm its executable ID, target behavior, and suitability for the current map.
- A successful skill read or add does **not** prove that the skill can be executed. If `run_skill` reports “not found,” blacklist that exact ID for the rest of the run. Do not reread or retry it. Do not spend further turns creating near-identical skills to work around this failure.
- Do not use a one-step navigator repeatedly as if it were a route planner. Stop if it oscillates, fails to reduce distance, or revisits a recent tile.
- Do not create multiple near-identical skills after a failure. If no suitable verified skill exists, either use short, evidence-supported movement or prototype one navigator with `run_code`, test it, save it, and use the authoritative returned ID.
- A failed tool call is not a game action. Correct a clear parameter error once; otherwise switch to a supported alternative.
- When an analysis, memory, skill, or subagent tool call is useful, do not let administrative work replace gameplay. Finish the turn with the required game action (`press_buttons` or `run_skill`) when the current state supports one.

### Subagent call discipline

- For a registered subagent, provide its `subagent_id` only. For an inline subagent, provide its `config` only. **Never provide both.**
- Repeating the same malformed call does not test a new approach. After one parameter error, correct the exact error once or stop using that approach.
- Use a subagent only when its autonomous multi-turn behavior adds value. Do not invoke one merely to avoid choosing the next supported action.
- If the subagent call fails, treat it as no action and continue with an available supported action. Never repeat the same malformed call.

### Known skill IDs not to call

Do not call these IDs; prior attempts found them missing, unusable, or otherwise unsuitable:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_exit_bfs_3step`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`, `fresh_local_bfs_3step`, `mtmoon1f_local_bfs3`, `skill_0055`, `mtmoon_b1f_local_bfs3`, `mtmoon1f_bfs_checkpoint_nav_12064`, `mtmoon1f_exit_bfs_checkpoint`, `live_bfs_route_three`, `mtmoon1f_exit_avoid_warps_exec`.

Additional skill cautions:

- `skill_0047` executed one local step, not a multi-tile route; it reversed a prior southward move when aiming at `(14,35)`. Do not keep calling it if it oscillates or fails to reduce distance.
- `skill_0037` has falsely reported battle text while overworld control was active. Inspect the screen if it stops for that reason; do not repeat unchanged.
- `skill_0004` and `navigate_bfs` errored with `name 'globals' is not defined`. Do not use those implementations unchanged.
- `skill_0065` is behavioral-only; do not call it with `run_skill`.
- `route4_ordinary_floor_3step` and `live_bfs_checkpoint_nav` were read but `run_skill` reported “not found.” Do not retry those IDs.
- `b2f_to_b1f_warp21_17_nav` was read but `run_skill` reported “not found.” Do not retry it or treat the read as proof it ran or moved the player.
- `fresh_mtmoon_b2f_waypoint_bfs` was added, but `run_skill` reported “not found.” Do not retry it or assume it moved the player.

## 5. Failed moves and dialogue

### Failed-move protocol

When a move produces no confirmed displacement:

1. Check the actual input, current mode and position, movement preview, and tile tested.
2. Decide whether it was a genuine failed move or delayed/pre-action state reporting.
3. If confirmed, record the exact failed move or route assumption.
4. Choose a different test supported by fresh evidence.
5. If the same action or belief fails three times, abandon it.

A preview or map marking a tile open is evidence to test it, not proof it is traversable from the current direction. One failed move does not prove an entire corridor or map component inaccessible. If a move fails twice from the same confirmed position, do not try it a third time without new evidence or a changed condition.

### Dialogue and battle transitions

- During dialogue, compare visible text or mode after each press. Unchanged coordinates are expected; they do not mean the input failed.
- If dialogue text remains unchanged, do not repeatedly claim it advanced. If the mode changes to overworld, stop advancing dialogue and resume from the fresh position.
- Finish each dialogue page before navigating. If a trainer battle starts, resolve it before resuming travel.
- After battle, dialogue, or a map transition, verify the actual screen, mode, map, and position before resuming a route.

## 6. Battle handling

- Use the visible screen and current mode to decide whether to navigate or handle a battle.
- At a battle introduction, press `A` once and inspect the resulting screen.
- At a command menu, inspect the visible cursor and options. Move one menu step at a time and verify the cursor before confirming.
- In a standard command menu, choose FIGHT and a suitable move based on opponent, party HP, status, and available PP.
- For optional wild battles where escape is appropriate, navigate to RUN from the visible cursor position, confirm it, inspect the result, advance any success message, and verify that overworld control returned.
- The sequence **FIGHT → DOWN to ITEM → RIGHT to RUN → A → advance success message** is usable only when the visible cursor and menu layout match. If the cursor is already on RUN, press `A` rather than moving it again.
- Do not select RUN repeatedly merely because the state still says “battle.” Inspect whether the screen shows an escape message, failed escape, or continuing battle.
- After an escape message, do not assume the next `A` returns to free movement. Inspect the next screen and resolve whatever is actually present. A nearby trainer may trigger dialogue or battle as control resumes.
- For NPC interaction, verify position, facing direction, and that the NPC is directly in front before pressing `A`.
- Battle coordinates remaining unchanged are expected and do not indicate that escape or movement failed.

## 7. Memory and adaptation

- Store verified mechanics, transitions, battle outcomes, useful routes, and meaningful failures in memory. Include what was pressed and what changed. Label untested explanations as hypotheses.
- After a meaningful transition, record the actual landing and the specific next test it enables.
- Record known loops and failed tests precisely. Update them when fresh evidence changes the route model.
- Read memory only when it could change the next decision. Retrieve the specific relevant entry rather than claiming to have checked it.
- Memory supports planning but does not replace the live map. If memory conflicts with fresh evidence, trust the fresh evidence and update memory when appropriate.
- Do not store every routine tile movement. Store meaningful route discoveries, transitions, mechanics, and failures.
- After administrative work, resume useful gameplay promptly. Do not replace gameplay with repeated reads, audits, malformed calls, or route narration.

## 8. Mt. Moon and Route 4 route ledger

Use this as a record of tested routes, not as a substitute for the current map or position.

### Route 4

- From Route 4 `(8,17)`, moving south transitioned to Route 3 `(58,0)`; pressing UP there returned to Route 4. This round trip is known and unproductive by itself.
- Route 3 north-edge `(57,0)` returned to Route 4 `(7,17)`. The Route 3 east-side pocket around `x56–63`, `y0–9` was explored; no relevant onward transition was established.
- Route 4 southern ledge `(12,17)` was reached from `(12,16)` and transitioned to Route 3 `(62,0)`.
- A northern corridor was traversed from approximately `(13,6)` east to `(19,6)`. The east tile at `(20,6)` was reported blocked. From `(19,6)`, moving south reached `(19,7)`, `(19,8)`, and a south-pointing ledge at `(19,9)`; moving DOWN crossed the ledge and landed at `(19,10)`.
- The Route 4 area around rows 10–14 has repeatedly produced a local loop or pocket. Eastward movement from around `(19,10)` is blocked. A DOWN attempt from `(19,10)` failed.
- The corridor around `(13,14)` connected north through `(13,13)`, `(13,12)`, `(13,11)`, and `(13,10)`, leading back toward the upper corridor. This is a recovery path, not evidence of eastward access to Cerulean.
- Attempts to move north from below the south-pointing ledge near `(18,9)` did not move. Do not retry unchanged.
- The upper corridor near `(13,6)` through `(19,6)`, the southbound ledge route to `(19,10)`, the west-side corridor around `x13–19`, rows 10–12, and lower pocket around rows 13–14 have been revisited repeatedly. Do not restart the circuit without a specific new test.
- Recent movement along row 10 oscillated around `x16–18` without reaching a new branch. Do not continue reversing there.
- Route 4 tests into down-ledge tiles around `(17,10)`, `(18,10)`, and `(19,10)` did not move. Do not repeat unchanged.
- Several far Route 4 targets, including `(89,6)` and `(89,4)`, returned “No path found” from particular start positions. These failures do not prove the whole map inaccessible.
- Memory indicates continuing east on Route 4 leads toward Cerulean. If that remains relevant, inspect fresh connections and reachable boundaries for an eastward route. Do not dismiss it solely because a move failed in the west-side pocket.
- Do not respond to a difficult Route 4 route by immediately entering a known Mt. Moon entrance and retracing a known cave route. First check fresh Route 4 connections and reachable boundaries for another objective-relevant route.
- Distinguish cave entrances by exact coordinates and listed destination. Do not conflate Mt. Moon 1F and B1F.

### Mt. Moon 1F

- MtMoon1f `(14,35)` is a verified entrance/return to Route 4. From Route4 `(18,6)`, moving UP entered MtMoon1f at `(14,35)`. This is not the far exit to Cerulean and does not complete an objective that excludes the Route 4 return.
- MtMoon1f warp `(17,11)` led to B1F `(25,9)` and returned to MtMoon1f `(17,11)`. Warp `(25,15)` led to B1F `(25,15)`.
- The eastern corridor around `(25,14)` and `(21,13)` was verified. A direct west route was blocked near `(19,13)` and `(19,12)`; `(20,12)` and `(20,11)` were walkable.
- A previously traversed route went from around `(30,15)` west to `(26,15)`, north through the eastern passage to `(30,7)`, west to `(17,7)`, then south to `(17,11)`. Do not repeat it without a specific new test.
- The route around `(21,20)` north to `(21,15)`, then east toward `(25,15)`, led to B1F `(25,15)`. Do not repeat merely to revisit the same connector.
- The lower-east corridor around `(20–22,28–33)` was traversed repeatedly while trying to reach the southern exit. Do not oscillate there. Recheck live state before relying on any remembered route.
- A suspected Potion at `(20,33)` was not visibly collected. Do not assume it is in the bag.
- Wild Zubat, Geodude, and Paras encounters can interrupt cave travel. After escaping, advance the success message and verify overworld control and actual position.

### B1F and B2F

- B1F warp `(5,5)` led to MtMoon1f `(5,5)`. The west corridor was traversed south to `(5,17)`, then east to `(20,17)`; moving right from `(20,17)` entered B2F at `(21,17)`.
- B1F `(13,27)` led to B2F `(15,27)` and returned to B1F `(13,27)`. This round trip was repeated without onward progress; do not repeat without new evidence.
- B1F `(17,11)` led to B2F `(25,9)`. On B2F, a route continued west along row 8 and south through the channel at `x17` to the B2F warp at `(17,11)`.
- B1F connector `(21,17)` leads to B2F, but the known transition alone does not establish onward progress toward Cerulean.
- Prior path tests from particular B1F/B2F positions—including `(21,17)`, `(25,15)`, `(5,5)`, `(25,9)`, and `(6,7)`—returned “No path found” for some targets. These failures apply only to the tested start, target, and assumptions.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Reaching `(29,25)` is not evidence of an exit.
- B2F Rocket NPCs at `(15,22)` and `(29,11)` produced ordinary dialogue, not battles, and no access change was observed. Do not revisit without a new hypothesis.
- The reachable B2F component depends on the landing and live paths. A listed warp such as `(5,7)` or `(21,17)` may be outside the current component.
- The Rocket at `(15,22)` blocked the direct north step from `(15,23)`. Moving right to `(16,23)` and then up to `(16,22)` was a verified local bypass; this does not establish an onward exit.
- B2F `(15,27)` has been used as a return connector to B1F `(13,27)`. Reaching it is not evidence of an onward exit.
- The B2F eastern spur was explored from around `(29,27)` north to `(29,22)` and yielded no verified onward exit. Do not repeat without new evidence.
- B1F’s lower passage was traversed west from around `(25,26)` toward the listed B2F connector `(13,27)`, reaching approximately `(17,27)`. Do not repeat this approach just to reverse again.
- The MtMoon1f connector `(25,15)` to B1F `(25,15)` is already verified. Entering it again is not, by itself, a new test.
- If B2F landing `(25,9)` is confirmed, do not declare it isolated based on one speculative or incomplete reachability result. The recorded route goes west along row 8 and then south through the channel at `x17` toward `(17,11)`. Check the live grid and test the relevant route segment before concluding there is no onward path.

### Recent B2F route observations

- The B2F north–south corridor around `x=13`—including `(13,8)` through `(13,18)`—has been traversed repeatedly. Do not continue down and back up it unless that movement follows a newly verified route to a specific untested branch.
- The `(21,17)` B2F connector has repeatedly been selected using the vague rationale “test B1F onward access.” **Do not target it again for that rationale.** It is already a known connector and repeated approaches have not established objective-relevant onward progress. Reconsider it only if fresh evidence identifies a specific, untested B1F segment reachable from its landing.
- The distinct B2F warp `(5,7)` is a candidate connector, not a verified exit. Its listed B1F destination does not establish progress toward Cerulean.
- Prior audits disagree about whether `(5,7)` is reachable from various starting positions. Re-evaluate from the exact fresh position and state the movement assumptions. A reachability result from another position is not proof of reachability now.
- From B2F `(13,7)`, UP did not move; RIGHT reached `(14,7)`, and UP from `(14,7)` reached `(14,6)`. Do not repeat UP from `(13,7)` unchanged or infer that the entire upper passage is inaccessible.
- The Super Nerd at `(12,8)` triggered dialogue during prior travel toward `(5,7)`. Finish dialogue and resolve any battle before moving again; do not treat the trainer as a safe bypass tile.
- A wall at `(8,7)` and fossils blocked parts of the upper corridor during prior exploration. Do not oscillate around `(11–13,7)` based on an assumed route. Use the fresh grid and an actionable path under explicit movement assumptions.
- The upper passage around `(10–13,6–7)` has produced blocked moves and conflicting reachability assumptions. Do not treat a walkable preview as proof that a move works; test a supported adjacent tile once, verify the actual position, and adapt.
- The candidate `(5,7)` route was explored from the west-adjacent passage. One ordinary-tile audit reported it unreachable from a later position, while earlier reasoning asserted reachability. Treat those claims as conflicting and unverified; do not repeat the same route narration or conclude global inaccessibility. Use fresh state and exact path output to choose a different reachable branch if the route is blocked.

## 9. Current checkpoint and priority

- The recent live objective was: **“Explore Mt. Moon's connected floors and find the far exit to Cerulean City; do not count the Route 4 entrance/return warp as the exit.”** Read the exact live objective again; do not assume it is unchanged.
- The latest trajectory ended around MtMoonB2f `(13,14)`, but the next fresh state is authoritative.
- From the next fresh state, choose one reachable, objective-relevant waypoint and act on it. Do not default to the repeatedly traversed `x=13` corridor, the known `(21,17)` connector, or a known loop merely because other routes are difficult.
- The `(5,7)` connector remains only a candidate. If its live route is not established from the current position, choose a different nearby, reachable branch or inspect a concrete untested connection. Do not spend repeated turns alternating between route claims, audits, and the same corridor.
- Do not claim that a pathfinding audit found a route unless the actual returned output contains that route and its next step. If the tool output is not available, perform one evidence-supported short move and inspect the next fresh state.
- Do not repeatedly invoke a skill that reported “not found,” use a skill ID from its display name, or pass both `subagent_id` and `config`.
- Use one purposeful inspection only when its result can change the next action. Then act on its actual result rather than making more speculative tool calls or narrating a route.
- Keep the next decision grounded in the fresh mode, map, position, and returned tool results. After an inspection or planning call, take a supported game action promptly.
