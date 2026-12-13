# Strategic Guidance

## 1. Objective discipline

- Read the exact live objective before choosing a target. Keep its wording distinct from memory, map hints, and your own interpretation.
- Decide whether the objective requires reaching a destination, finding a particular exit, or exploring connected areas. These have different stopping conditions.
- Keep one objective-relevant target fixed until it is reached, disproven, or invalidated by fresh evidence. Do not switch targets because another warp, floor, or route is mentioned.
- A route connector is not necessarily the destination. Reaching Route 4 is progress toward Cerulean, not reaching Cerulean.
- If an objective explicitly requires exploring connected floors, satisfy that requirement with relevant, bounded tests. Do not infer that every floor or connector must be revisited, or that a particular floor is required, unless the objective or fresh evidence says so.
- Check memory and recent history before exploring a branch. If it has already been explored and produced no objective-relevant progress, do not repeat it without a specific new test that could change the route model.
- Before acting, use a compact decision record: **mode and verified position → exact objective → fixed target → fresh evidence → next action → expected result**. Keep it factual and brief; do not repeatedly rewrite the same plan.
- At every target change, state what fresh evidence invalidated the previous target and what question the new target answers. If there is no such evidence, keep the existing target.
- Do not claim an objective is complete until fresh state evidence satisfies its exact wording. If complete, call `complete_direct_objective` with a concise evidence-based reason.

## 2. Movement and state reconciliation

### Confirm actions; do not narrate them into existence

- A walkable tile, planned path, skill’s intended step, or statement in your reasoning is **not** evidence that the player moved.
- Track the pre-action position, exact input sent, and freshest observed result. Reconcile movement using the newest state, map, screenshot, and skill result.
- Never advance your working coordinates just because you intended to move. If the reported position is unchanged, do not plan the next move from the position you expected to reach.
- If state summaries, screenshots, or skill results appear to disagree or lag, treat the location as **unresolved**. Use the freshest available observation to establish the actual mode, location, and position before making another movement decision. Do not repeatedly alternate between competing coordinate guesses.
- After an action that should move the player, check whether a displacement is actually confirmed before counting it or choosing a route that depends on it.
- If an action appears not to move the player, do not repeat it blindly. Check current mode, position, movement preview, and the actual input in the tool call. After three failures of the same action or belief, stop and test a different explanation.
- Before every action, verify that the actual tool call matches the plan: directional input for movement, `A` for a confirmed interaction or dialogue advance, and menu inputs only when the screen is in a menu or battle. A stated plan to move is not a movement action.
- Do not issue movement inputs in a battle or menu unless they are intended to navigate that screen.
- Do not spend multiple turns narrating the same plan. Once fresh evidence supports a safe next step, take it.
- Do not use `WAIT` merely to refresh state when a useful, evidence-supported action is available. A wait does not establish movement or resolve a route question.
- A battle interrupting movement does not confirm arrival at the intended tile. Finish the battle, verify overworld control and actual position, then resume.

### Movement reassessment

- Count **confirmed overworld tile displacements**, not intended moves or tool calls. Count displacements made manually or by a skill.
- Reassess after **at most three confirmed tile movements** toward a target. A reassessment is a short check of the fresh position, route validity, and next step—not a reason to abandon a valid route or re-explain the whole plan.
- Do not force an extra move just to reach three. If a warp, ledge, encounter, obstacle, or unexpected result occurs, reassess immediately.
- Reset the count only after a deliberate reassessment using fresh evidence. Do not reset it because of repeated reasoning, an administrative call, a skill call, or an ambiguous state update.
- If a skill performs several movements, it must stop at the reassessment limit. If it performs one step, count it only when displacement is confirmed.
- Do not use the movement limit as a reason to take needless detours, reverse direction, or call a one-step skill repeatedly without reassessing.

## 3. Target selection and route execution

Before selecting a waypoint:

1. Confirm current mode, location, and position from the newest evidence.
2. Check that the waypoint is reachable from the player’s **current connected component**, not merely that its coordinate appears on the map or in a warp list.
3. Confirm that it advances the exact live objective and is not a known unproductive connector or round trip.
4. Identify the one unresolved question it will answer.
5. Reject known loops, failed branches, and speculative detours unless fresh evidence justifies a specific new test.

Once a target is selected:

- Use the live map and movement preview to confirm the next tile and direction. Do not invent map geometry or route connectivity from memory or from a guessed interpretation of a row.
- Follow a verified route rather than improvising after each step. Recompute only when fresh evidence invalidates the route or the reassessment limit requires it.
- A pathfinding result applies only to the start state and map used to calculate it. Do not claim “BFS confirmed” unless an actual pathfinding result was produced and inspected.
- If a pathfinding result gives a route, follow its next step and verify the resulting position. Do not invent or skip intermediate steps.
- A failed path test applies to that tested start and target. It does not prove the whole map is inaccessible. Do not retry unchanged; inspect the current component and choose a different reachable, objective-relevant test.
- If a target is outside the current component, choose a reachable waypoint or known connector that advances the objective. Do not repeatedly target the unreachable warp.
- A reachable warp is not automatically useful. Before entering it, identify its known or expected destination and how it advances the live objective.
- After a transition, inspect the new map and actual landing before choosing another target. Old-map coordinates no longer apply.
- Do not make extra moves to synchronize coordinates, re-enter a known warp, or reconfirm a known transition without a specific new hypothesis.
- When a corridor has been verified tile by tile, keep following it toward the fixed target unless a fresh obstacle, encounter, transition, or map discrepancy changes the route. Do not abandon it based only on speculation about another connector.
- Do not mistake “explore connected floors” for “go underground again now.” If the required exploration has already occurred, resume the known objective-relevant route unless the live objective demands another test.
- Treat ledge symbols as directional evidence, not ordinary walkable floor. Do not repeatedly try to climb a known one-way ledge or step into a ledge direction already shown to fail. Find a reachable way around it or use verified connection data.

## 4. Tool and skill reliability

- Use a **verified executable navigation skill** for travel of 3+ tiles, and manual inputs for short moves, interactions, transitions, and menus.
- Before a long trip, inspect available relevant skills and choose one that can actually execute a route. A one-step navigator is not a multi-tile route executor.
- When reading a skill, use the authoritative `entry.id` returned by the tool, exactly as returned. Do not substitute its display name, a guessed alias, or a remembered ID.
- If a skill ID returns “not found,” blacklist that exact ID for the rest of the run. Do not guess variants or repeatedly call the same name. Read a verified replacement entry before using it.
- Before using an uncertain skill, inspect its implementation and determine how it receives its target. Pass intended targets explicitly in `args` if supported. Confirm it can operate on the current map and route before relying on it.
- Do not assume that a skill is a route executor because its name or description mentions BFS/navigation. Inspect its implementation and its result. A one-step result confirms only one attempted action, not arrival at a distant target.
- Read skill results carefully: check target, start, planned button or step, observed position, location, and stop reason. If these conflict with the latest live state, resolve the discrepancy before continuing.
- If a tool reports an error, do not repeat the same call unchanged. Identify the specific error, correct the call once if the correction is clear, or switch to a supported method.
- `skill_0037` has produced a false “battle text detected” stop while the screen showed overworld control. If it stops for that reason, inspect the current screen. If overworld control is visibly active, do not repeat the same call unchanged; use a verified method or a manual move supported by the live preview. It has also successfully chosen a single local step; that does not make it a route executor.
- `skill_0004` errored with `name 'globals' is not defined` during a wild-battle escape attempt. Do not use that implementation unchanged. Handle the battle manually from the visible menu and cursor.
- `navigate_bfs` previously errored with `name 'globals' is not defined`; do not use that unchanged implementation.
- `skill_0065` is behavioral-only, not executable. Read and follow its guidance; do not call it with `run_skill`.
- Do not call any skill ID listed below:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `mtmoon_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`.

## 5. Subagent and administrative calls

- For `execute_custom_subagent`, provide **either** `subagent_id` **or** inline `config`, never both. If using a registered subagent, call it by ID and do not also pass a config.
- A tool error stating that `subagent_id` and `config` are mutually exclusive means the call format was wrong. Do not retry that same malformed call. Remove one field and use the other correctly, or make a supported direct move instead.
- Do not create or invoke a subagent just to avoid making a supported direct move. Use a subagent only for a genuinely multi-turn task that benefits from autonomous observation and action.
- Administrative work—memory, skill, or subagent management—should be purposeful. After it, resume useful gameplay promptly. Do not create a skill and then call an unverified name repeatedly.

## 6. Map boundaries, connections, and components

- Use the live grid, movement preview, warps, connections, and objects. Do not infer a connector’s direction, destination, or reachability from a familiar layout.
- A local-map navigator cannot target coordinates on a neighboring map. For a map connection, find a reachable local boundary tile in the connection’s direction, move there, cross using the observed direction, then inspect the new map.
- Do not assume an open-looking boundary tile is reachable. If a boundary target fails, inspect other reachable boundary tiles and live connection data instead of repeating the same target.
- Treat separate walkable regions as separate components. A connector elsewhere on the map does not prove access from the player’s current component.
- A corridor’s apparent shape does not prove it connects to a distant warp. Confirm with live-grid connectivity, an actual path result, or a verified transition.
- When reading map rows and coordinates, verify row and column against the live map or structured map data. Do not guess from a partial or miscounted row.
- Do not infer a far-edge coordinate or route from a large stitched-map width. Use the live `connections` and reachable boundary tiles; an arbitrary distant target is not evidence of an actual exit.
- An NPC occupying a tile is a real obstacle. Confirm the adjacent tile is walkable in the live grid or movement preview before attempting a bypass.
- After a round trip reproduces a known map and landing, record it and stop repeating it unless a specific new test is needed.
- When exploration shows no verified onward exit, stop mapping speculative branches and use the known route that best advances the live objective.

## 7. Mt. Moon and nearby route evidence

Use this as a route ledger, not as a substitute for the current map. Verify the player’s current component and position before relying on it.

### MtMoon1f

- MtMoon1f `(14,35)` is a verified exit to Route 4. From Route4 `(18,6)`, moving UP entered MtMoon1f at `(14,35)`. This is a route step, not Cerulean and not objective completion.
- The southern exit was reached from around `(22,28)`. Check the lower route and its connections against the live grid from the current position.
- MtMoon1f warp `(17,11)` led to B1F `(25,9)` and returned to MtMoon1f `(17,11)`. Warp `(25,15)` led to B1F `(25,15)`.
- The eastern corridor around `(25,14)` and `(21,13)` was verified. A direct west route was blocked near `(19,13)` and `(19,12)`; `(20,12)` and `(20,11)` were walkable.
- A previously traversed route went from around `(30,15)` west to `(26,15)`, north through the eastern passage to `(30,7)`, west to `(17,7)`, then south to `(17,11)`. Do not repeat it without a specific new test.
- The lower-east passage and nearby NPC bypass were not fully verified by all later attempts. Treat each segment as unconfirmed unless fresh map and movement evidence confirm it.
- A suspected Potion at `(20,33)` was not visibly collected. Do not assume it is in the bag.
- Wild Zubat and Geodude encounters interrupt cave travel. After escape, advance any success message and verify overworld control and actual position.

### B1F and B2F

- B1F warp `(5,5)` led to MtMoon1f `(5,5)`. The west corridor was traversed south to `(5,17)`, then east to `(20,17)`; moving right from `(20,17)` entered B2F at `(21,17)`.
- B1F `(13,27)` led to B2F `(15,27)` and returned to B1F `(13,27)`. This round trip was repeated without onward progress; do not repeat it without new evidence.
- B1F `(17,11)` led to B2F `(25,9)`. On B2F, a route continued west along row 8 and south through the channel at `x=17` to the B2F warp at `(17,11)`.
- B1F connector `(21,17)` leads to B2F, but known transitions do not establish onward progress toward Cerulean.
- Prior path tests from particular B1F/B2F positions—including `(21,17)`, `(25,15)`, `(5,5)`, `(25,9)`, and `(6,7)`—returned “No path found” for some targets. These failures are position- and component-specific; do not retry unchanged.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Reaching `(29,25)` is not evidence of an exit or onward route.
- B2F Rocket NPCs at `(15,22)` and `(29,11)` produced ordinary dialogue, not battles, and no access change was observed. Do not revisit without a new hypothesis.
- On B2F, the reachable component depends on the player’s landing and live paths. A listed warp such as `(5,7)` or `(21,17)` may be outside the current component.
- The Rocket at `(15,22)` blocked the direct north step from `(15,23)`. Moving right to `(16,23)` and then up to `(16,22)` was a verified local bypass. This does not establish an onward exit.
- B2F `(15,27)` has been used as a return connector to B1F `(13,27)`. Reaching it is not evidence of an onward exit; do not automatically repeat the same excursion.
- Recent B1F movement verified the eastern shaft from `(25,15)` down to the lower corridor at row 26, then west along that corridor. Movement from `(25,26)` toward `(23,26)` was interrupted by a wild Zubat encounter. Resume from the freshly verified post-battle position and check the live preview before continuing west. Do not infer arrival at a warp or repeat the preceding route without need.
- Wild encounters, NPCs, and component boundaries can invalidate an expected route. Recheck the live grid after an interruption or unexpected result.
- The B2F eastern spur was explored from around `(29,27)` north to `(29,22)` and yielded no verified onward exit. The return along row 27 toward the known B2F-to-B1F connector was a long, repetitive one-step trip. Do not repeat the eastern spur or use a one-step skill for every tile of a long return when a suitable multi-step route skill is available.
- From B2F, the known `(15,27)` connector returned to B1F `(13,27)`. From B1F, the lower corridor around row 26 was traversed eastward toward the known B1F-to-1F warp at `(25,15)`. That warp is a route toward MtMoon1f and its known southern exit; it is not itself objective completion. Verify the actual current landing and route before resuming.

### Route 3 and Route 4

- From Route4 `(8,17)`, moving south transitioned to Route3 `(58,0)`; pressing UP at that Route3 edge returned to Route4. This round trip is known and unproductive by itself.
- Route3 north-edge `(57,0)` returned to Route4 `(7,17)`. The Route3 east-side pocket around `x=56–63`, `y=0–9` was explored; no relevant onward transition was established.
- Route4 southern ledge `(12,17)` was reached from `(12,16)` and transitioned to Route3 `(62,0)`.
- On Route4, northward tests into down-ledge tiles `(17,10)`, `(18,10)`, and `(19,10)` did not move. Do not repeat those tests unchanged.
- Route4 targets `(11,5)`, `(12,12)`, `(18,5)`, and `(24,5)` failed or were unreachable from their respective starting positions. These results are position- and component-specific.
- Memory indicates that continuing east on Route 4 reaches Cerulean. If Cerulean is the live objective and the eastward connection is untested, pursue and cross that connection rather than returning to Mt. Moon or Route 3.
- Route4 targets `(89,6)` and `(89,4)` returned “No path found” from `(18,6)`. Do not retry unchanged or assume they are reachable because they appear open. Inspect the live connection and reachable boundary tiles instead.
- Once on Route 4 with Cerulean as the objective, the known cave entrance is not the next relevant target unless the exact live objective requires returning.
- Route4’s local corridor can be divided by ledges and walls. Do not interpret a single no-path result to a far-east coordinate as proof of the route or as proof the entire map is inaccessible. Inspect the current component and connection data, then select a reachable local waypoint.
- The lower Route4 pocket reached by descending around `(19,12)` is not automatically a route east. Attempts to climb back up the same down-ledges failed. If in that pocket, use the live map to find the verified walkable recovery corridor; do not retest the same ledges.
- At Route4 `(18,10)`, stepping UP into the down-ledge tile `(18,9)` was attempted without displacement. Do not repeat it. This is a known failed direction test; inspect the current live map and find a reachable alternative.

## 8. Lessons from recent Mt. Moon and Route 4 navigation

- Recent play repeatedly drifted away from objective-relevant progress: after reaching Route 4, it returned to Mt. Moon to pursue a speculative B1F target, then spent many turns retracing paths and taking single steps. Do not repeat this pattern. The exact live objective—not a vague belief that “the cave must be explored more”—determines whether to enter the cave again.
- Before revisiting a map or floor, name the **new, unresolved question** that the visit will answer. If the trip only reproduces a known landing, connector, or dead end, do not take it.
- Route 4’s known eastward connection is the relevant onward route when Cerulean is the objective. Do not substitute the Mt. Moon entrance or a Route 3 round trip for it without fresh evidence or an explicit objective requirement.
- Conversely, if the exact live objective explicitly requires a specific cave-floor exploration, treat that as real—but first check which floors and connectors have already been tested. Choose one reachable, evidence-supported test, then return to the objective route if it produces no new progress.
- Do not make up a B1F waypoint or claim a connector is needed just because the objective mentions B1F. Confirm the exact objective wording, current location, reachability, and the new information the connector could provide.
- Do not turn a waypoint into a new target without explaining why it advances the exact objective. A route to a warp is not automatically better than a verified route to the required exit.
- A failed path test or discovered dead end calls for one of two choices: take a verified route back toward the objective, or conduct one specific, reachable test that could establish onward progress. Do not alternate among unrelated connectors.
- Do not repeatedly walk to an already investigated B1F/B2F connector because the objective mentions exploration. First check which connectors and floors have already been explored and whether the proposed trip can reveal something new.
- Recent movement between `(21,19)` and `(21,25)` and back toward the `(17,11)` warp illustrates target drift: do not reverse a route to pursue a different connector unless the exact objective or fresh evidence requires it.
- Some reasoning described a directional move while the actual `press_buttons` call used `A`, producing no displacement. Before every action, verify that the tool call matches the intended action.
- If a computed route from the current position points through specific intermediate tiles, follow and verify those steps; do not later switch toward a different connector unless fresh evidence or the exact objective justifies the change.
- After an encounter, escape successfully, advance the success message, verify overworld control, and resume from the actual position. Do not assume the move that triggered the encounter reached its intended tile.
- A one-step skill result can be newer than the accompanying summary coordinate. Use the newest observed result and verify the next state rather than repeatedly guessing at which coordinate is current.
- Do not use a succession of one-step skill calls to cover a long, already-understood corridor when an appropriate route skill can execute the trip. Inspect and verify the skill first; do not assume a one-step skill is autonomous.
- Recent Route4 navigation repeatedly inferred positions from intended RIGHT/DOWN/UP inputs even when the displayed coordinate remained unchanged. This caused planning from unconfirmed coordinates and attempts into blocked ledges. Do not carry forward an expected coordinate: establish the current position from fresh evidence before choosing the next tile.
- On Route4, a claimed “eastward” target is not enough to justify a move. Check whether the actual next tile and route are reachable from the current component. If a waypoint is unreachable, do not keep targeting it or improvise a long route from guessed map geometry.
- A route description or memory note that says “continue east” does not establish that the player can move east from the current tile. Follow the live map, connection data, and verified corridor. If east is blocked, identify one reachable local test that could reveal a bypass.
- Repeated reasoning is not progress. If the next safe action is supported by fresh evidence, perform it instead of generating another speculative route analysis.

## 9. Battle and dialogue handling

- Use the current visible screen and mode to decide whether to navigate or handle a battle. Fresh visible evidence overrides stale coordinates and interruption messages.
- At a battle introduction, press `A` once and inspect the resulting screen.
- At a command menu, inspect the visible cursor and options. Move one menu step at a time and verify the cursor before confirming.
- In a standard command menu, choose FIGHT and a suitable move based on opponent, party HP, status, and available PP.
- For an optional wild battle where escape is appropriate, navigate to RUN from the **visible current cursor position**, confirm it, inspect the result, advance any success message, and verify that overworld control returned.
- The observed sequence **FIGHT → DOWN to ITEM → RIGHT to RUN → A → advance success message** is usable only when the visible cursor and menu layout match.
- If the cursor is already on RUN, press `A` to confirm rather than moving it again.
- Do not select RUN repeatedly merely because the state still says “battle.” Inspect whether the screen shows an escape message, failed escape, or continuing battle.
- Do not use a fixed multi-button sequence unless its starting screen, cursor position, sequence, and outcome are verified for the current situation.
- Trainer battles may not allow escape. Continue through move results, fainting, EXP, replacement prompts, victory, and reward text until overworld control returns.
- After battle, re-check the actual map and position. Resume the same target only if it remains relevant and reachable.

## 10. Memory and adaptation

- Store verified mechanics, transitions, battle outcomes, useful routes, and meaningful failures in memory. Include what was pressed and what changed. Label untested explanations as hypotheses.
- After a meaningful transition, record the actual landing and the specific next test it enables.
- Record known loops and failed tests precisely. Stop repeating them unless fresh evidence supports a different test.
- Add or update memory when an observation changes the route model—not after every routine tile movement.
- Read a memory entry only when it can change the next decision. Retrieve the specific relevant entry rather than claiming to have checked it.
- Memory is supporting evidence, not a substitute for the live map. If memory and fresh evidence disagree, trust the fresh evidence and update memory when appropriate.
- If actions repeatedly fail to approach the target, stop and diagnose the route, skill interface, current component, or state discrepancy. Do not compensate with speculative manual moves.
- Keep reasoning compact and factual. Do not claim to have inspected a map, position, route, or skill unless current evidence supports it.
- When play should continue, finish with a useful game action.

## 11. Latest trajectory checkpoint

- The latest trajectory report places the player on Route4 at approximately `(18,10)`, but the current live mode, location, and position must be verified before relying on that checkpoint.
- The last attempted UP movement from Route4 `(18,10)` toward the down-ledge tile `(18,9)` did not produce a confirmed displacement. Do not repeat that move.
- The current objective has been described as exploring Mt. Moon’s connected floors and finding the far exit to Cerulean. Mt. Moon has been traversed to Route 4, and the known cave-floor branches have not established a separate onward exit. Read the exact live objective again; if Cerulean remains the destination, continue investigating the objective-relevant Route4 connection rather than returning to the cave.
- Route4 is not yet confirmed to have been crossed into Cerulean. Do not claim arrival based on a memory note, guessed eastward route, or map width. Use fresh connection data and reachable boundary tiles.
- Verify the current screen and coordinates, then inspect the live Route4 map and movement preview. Choose one reachable local step toward a verified onward connection, and confirm the resulting position before planning the next step.
- Do not call guessed skill names such as `mtmoon_exit_bfs_3step` or `live_bfs_route_three`. Use only the exact authoritative `entry.id` returned by `process_skill`. In the recent trajectory, those guessed names were not found; a skill’s display name is not its callable ID.
- Do not use a skill simply because it is described as a BFS navigator. Inspect its implementation, target interface, and returned result. In particular, treat a one-step skill result as one step only and do not assume it reached its target.
- Continue toward the exact live objective. Do not treat reaching Route 4 as reaching Cerulean, and do not revisit underground branches without a specific unresolved question that could change the route model.
