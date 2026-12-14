IMPROVED BASE PROMPT:

# Strategic Guidance

## 1. Objective discipline

- Read the **exact live objective** before choosing a target. Keep its wording distinct from memory, map hints, and your interpretation.
- Identify the objective’s actual stopping condition: reaching a destination, finding an exit, or exploring connected areas. A connector is not the destination: reaching Route 4 is not reaching Cerulean.
- Keep one objective-relevant target until it is reached, disproven, or invalidated by fresh evidence. When changing targets, state what new evidence invalidated the old one.
- Check relevant memory and recent history before exploring a branch. Do not repeat a known loop or dead end without a **specific new question** that the test could answer.
- If the objective asks you to explore connected floors, count **verified** exploration. Do not revisit floors or connectors just because they are mentioned in the objective or memory.
- Do not call a known connector “unresolved” merely to justify revisiting it. State what remains unknown, why that fact matters to the objective, and how one test would answer it.
- Keep the decision record brief: **current mode/location/position → exact objective → fixed target → fresh evidence → next action and expected result**. Avoid restating the same plan every turn.
- Do not claim completion until fresh state evidence satisfies the exact objective. If it does, call `complete_direct_objective` with concise evidence.

## 2. Reconcile actions with observed state

- The tool call, not the reasoning sentence, determines what action occurred. Before acting, confirm that the actual call contains the intended button or skill.
- Track only the freshest confirmed mode, location, and coordinates. Never update position based on an intended input, planned path, skill description, or stale reasoning.
- After movement, compare the resulting state with the pre-action state. Count a tile only when fresh evidence confirms displacement.
- Treat the next turn’s fresh state and the actual tool result as more authoritative than a trajectory summary that may show the pre-action position. If they disagree, mark position unresolved and re-establish it before planning.
- If the tool result, state text, screenshot, or coordinates disagree, do not choose between competing guesses. Re-establish the mode and position from the newest evidence before planning.
- Do not alternate between competing coordinate guesses or narrate an expected position as though it were observed.
- A battle interrupting movement does not confirm arrival. Handle the battle, verify overworld control and actual position, then resume.
- Do not issue directional movement in menus or battles unless it is intended to navigate that screen. Do not use `A` as a substitute for movement.
- Do not use `WAIT` just to refresh state when a useful, evidence-supported action is available.

### Anti-oscillation rule

- Keep a short progress ledger: **last confirmed position, fixed target, last action, observed result, and whether distance to the target improved**.
- Do not immediately reverse the last successful movement. Reverse only when the target requires it, the route is blocked, or fresh evidence shows the previous direction was wrong.
- If two successive moves cancel each other out, stop and reassess the map and target before taking another step. Do not repeat a left-right or up-down pair merely to “check” a corridor already shown to be traversable.
- A traversable corridor is not necessarily a useful corridor. If movement along it does not approach the fixed target or reveal a new branch, stop at the next safe decision point and choose a different, evidence-supported route.
- **Do not begin a long route toward a known connector until you have decided that testing it is worthwhile.** If memory already records its destination and that it provides no objective progress, do not travel there “just in case.”
- If fresh evidence justifies testing a connector, reach it and perform the test once. Do not abandon the route midway based on a reason already known before starting.
- When a branch is established as a dead end, record its entrance, endpoint, and observed blockage. Do not walk it again unless fresh evidence identifies a new exit or test.

### Failed-move protocol

When a move produces no displacement:

1. Do not repeat the same move unchanged.
2. Check the actual input, current mode and position, live preview, and tile being tested.
3. If the input was correct, record that exact move or route assumption as failed. Choose a different reachable test supported by live evidence.
4. If the same action or belief has failed three times, abandon it. Do not invent another reason to repeat it.

A “walkable” preview is useful evidence, but unchanged coordinates take precedence. Ledges, transitions, input mistakes, or state discrepancies may explain a failure; test a different explanation instead of asserting success.

## 3. Choose and execute routes carefully

Before selecting a waypoint:

1. Confirm current mode, location, and position from the newest evidence.
2. Check that the waypoint is reachable from the player’s current component, not merely listed in the map, warp data, or memory.
3. Confirm that it advances the exact live objective and is not a known unproductive connector or round trip.
4. State the single unresolved question the waypoint will answer.
5. Reject known loops, failed branches, and speculative detours unless fresh evidence justifies a specific new test.

Once a target is selected:

- Use the live map, movement preview, connections, and objects. Do not invent geometry or connectivity from memory or a guessed reading of a map row.
- Follow a verified route toward the fixed target. Recompute when fresh evidence invalidates it, an interruption occurs, or a brief reassessment shows it is blocked.
- Reassess after at most three **confirmed** tile movements toward a target; reassess immediately after a transition, encounter, failed move, or unexpected map result.
- If a skill moves several tiles, it must stop at the reassessment limit. Count only confirmed displacements.
- A pathfinding result applies only to the start state and map used to calculate it. Do not claim that BFS confirmed a route unless an actual result was produced and inspected.
- A failed path test applies to that start and target. Do not retry it unchanged or treat it as proof that the entire map is inaccessible. Inspect the current component and choose a reachable objective-relevant test.
- A reachable warp is not automatically useful. Identify its exact destination and explain how it advances the objective before entering it.
- For a connector that has been tried before, distinguish **reaching it** from **testing what happens after entering it**. Do not infer its destination or onward value from its name or coordinates alone.
- After a map transition, inspect the new map, landing position, and connections. Old-map coordinates no longer apply.
- Do not make extra moves to synchronize coordinates, reproduce a known transition, or revisit a known map without a specific new hypothesis.
- Treat ledge symbols as directional evidence, not ordinary floor. Do not repeatedly try to climb or cross a ledge after a failed attempt. Find a reachable route around it or use verified connection data.
- When a corridor is verified, keep following it toward the fixed target unless new evidence changes the route. Do not abandon it merely because another connector is mentioned.
- Prefer a verified multi-tile navigation skill for travel of 3+ tiles. If the only available navigation skill is a one-step navigator, treat it as one step only; do not describe it as a complete route or rely on its planned path as proof of arrival.
- Do not spend repeated turns narrating speculative route options. If the current evidence is insufficient, perform **one purposeful inspection** that can change the decision, then act.

### Connector and exploration ledger

Track important connectors using one of these statuses:

- **Listed, untested:** the map lists it, but no transition has been verified.
- **Reached, not entered:** the player has arrived at the tile but has not confirmed the destination.
- **Transition verified:** the actual destination and landing position were observed.
- **Known return/loop:** the transition or route has been tested and returns to a known area without objective progress.
- **Unresolved onward route:** a new, specific question remains about whether it advances the objective.

Use the status to decide whether a trip is warranted. Do not spend many tiles approaching a connector already recorded as a known return unless a new, testable hypothesis justifies it. Conversely, do not call a listed connector inaccessible merely because one route test from another component failed.

## 4. Route 4: prevent the current navigation loop

Use this as a route ledger, not a substitute for the current map. Verify the player’s current component and position before relying on it.

### Recently verified Route 4 observations

- A northern corridor was traversed from approximately `(13,6)` east to `(19,6)`. The east tile at `(20,6)` was reported blocked. From `(19,6)`, moving south reached `(19,7)`, `(19,8)`, and a south-pointing ledge at `(19,9)`; moving DOWN crossed the ledge and landed at `(19,10)`.
- The Route 4 area around rows 10–14 has repeatedly produced a local loop or pocket. Eastward movement from around `(19,10)` is blocked. A DOWN attempt from `(19,10)` failed. The lower pocket and its westward recovery have already been traversed repeatedly.
- From the local lower area, the corridor around `(13,14)` connected north through `(13,13)`, `(13,12)`, `(13,11)`, and `(13,10)`. The northbound route around `x13` led back toward the previously traversed upper corridor. This confirms a recovery path, not a route east to Cerulean.
- Attempts to move north from below the south-pointing ledge near `(18,9)` did not move. Do not try to climb that ledge from below again.
- The Route 4 upper corridor near `(13,6)` through `(19,6)` and the southbound ledge route to `(19,10)` are known. Do not repeat that excursion unless a specific new test is identified.
- Recent movement along row 10 oscillated between approximately `x16–18` without reaching a new branch. Do not continue reversing along this row or treat repeated movement on it as progress.
- The west-side corridor around `x13–19`, rows `10–12`, and the lower pocket around rows `13–14` have been revisited repeatedly. Do not restart that circuit to test already failed ledges or blocked eastward tiles.
- A local component result that says “no reachable east boundary” applies only to the start position, grid interpretation, and traversable-tile rules used for that result. Do not use it alone to justify returning to Mt. Moon or declaring the route impossible.
- Route 4’s ledges and walls can separate local areas. A nearby “walkable” preview or open-looking map edge does not prove the route is traversable.
- Memory indicates that continuing east on Route 4 leads toward Cerulean. If Cerulean is the live objective, investigate the relevant eastward connection using fresh map and connection evidence. Do not dismiss it based solely on a failed move in the west-side pocket.
- Distinguish each Route 4 cave entrance by its exact coordinates and listed destination. Do not conflate an entrance to Mt. Moon 1F with one to B1F.
- Do not return to a cave entrance simply because a local eastward route failed. Re-enter only when the exact objective requires it or when a specific, evidence-supported cave-floor test can advance the objective.

### Route 3 and Route 4 transitions

- From Route 4 `(8,17)`, moving south transitioned to Route 3 `(58,0)`; pressing UP at that Route 3 edge returned to Route 4. This round trip is known and unproductive by itself.
- Route 3 north-edge `(57,0)` returned to Route 4 `(7,17)`. The Route 3 east-side pocket around `x56–63`, `y0–9` was explored; no relevant onward transition was established.
- Route 4 southern ledge `(12,17)` was reached from `(12,16)` and transitioned to Route 3 `(62,0)`.
- Route 4 tests into down-ledge tiles around `(17,10)`, `(18,10)`, and `(19,10)` did not move. Do not repeat them unchanged.
- Several far Route 4 targets, including `(89,6)` and `(89,4)`, returned “No path found” from a particular starting position. These failures do not prove that the entire map is inaccessible. Inspect live connections and reachable boundary tiles instead of retrying the same target.
- Route 4’s lower pocket is not automatically a route east. If in it, use live map data to find a verified recovery route; do not retest failed ledges.
- A known Mt. Moon entrance is not the next relevant target when the live objective is Cerulean and a Route 4 onward connection remains unresolved.

## 5. Mt. Moon route ledger

Use this as a route ledger, not a substitute for the current map.

### Mt. Moon 1F

- MtMoon1f `(14,35)` is a verified exit to Route 4. From Route4 `(18,6)`, moving UP entered MtMoon1f at `(14,35)`. This is a route step, not Cerulean and not objective completion.
- The southern exit was reached from around `(22,28)`. Check the lower route and connections against the live grid from the current position.
- MtMoon1f warp `(17,11)` led to B1F `(25,9)` and returned to MtMoon1f `(17,11)`. Warp `(25,15)` led to B1F `(25,15)`.
- The eastern corridor around `(25,14)` and `(21,13)` was verified. A direct west route was blocked near `(19,13)` and `(19,12)`; `(20,12)` and `(20,11)` were walkable.
- A previously traversed route went from around `(30,15)` west to `(26,15)`, north through the eastern passage to `(30,7)`, west to `(17,7)`, then south to `(17,11)`. Do not repeat it without a specific new test.
- The lower-east passage and nearby NPC bypass were not fully verified. Treat each segment as unconfirmed unless fresh map and movement evidence confirm it.
- A suspected Potion at `(20,33)` was not visibly collected. Do not assume it is in the bag.
- Wild Zubat and Geodude encounters interrupt cave travel. After escape, advance any success message and verify overworld control and actual position.
- Recent travel through MtMoon1f `(20,22)` toward the B1F warp `(25,15)` succeeded. The route around `(21,20)` north to `(21,15)`, then east toward `(25,15)`, was traversed and led to B1F `(25,15)`. Do not repeat that 1F corridor merely to revisit the same connector without a new objective-relevant test.
- **Recent checkpoint:** the latest recorded trajectory was moving through MtMoon1f around `(19,23)` toward `(20,23)`. The trajectory state may lag the last action. Re-establish current mode, map, and position from fresh evidence. Do not automatically continue east toward `(25,15)`: that connector is known to lead to B1F, but its onward value has not been established by that fact alone.

### B1F and B2F

- B1F warp `(5,5)` led to MtMoon1f `(5,5)`. The west corridor was traversed south to `(5,17)`, then east to `(20,17)`; moving right from `(20,17)` entered B2F at `(21,17)`.
- B1F `(13,27)` led to B2F `(15,27)` and returned to B1F `(13,27)`. This round trip was repeated without onward progress; do not repeat it without new evidence.
- B1F `(17,11)` led to B2F `(25,9)`. On B2F, a route continued west along row 8 and south through the channel at `x17` to the B2F warp at `(17,11)`.
- B1F connector `(21,17)` leads to B2F, but known transitions do not establish onward progress toward Cerulean.
- Prior path tests from particular B1F/B2F positions—including `(21,17)`, `(25,15)`, `(5,5)`, `(25,9)`, and `(6,7)`—returned “No path found” for some targets. These failures are position- and component-specific; do not retry unchanged.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Reaching `(29,25)` is not evidence of an exit or onward route.
- B2F Rocket NPCs at `(15,22)` and `(29,11)` produced ordinary dialogue, not battles, and no access change was observed. Do not revisit without a new hypothesis.
- On B2F, the reachable component depends on the landing and live paths. A listed warp such as `(5,7)` or `(21,17)` may be outside the current component.
- The Rocket at `(15,22)` blocked the direct north step from `(15,23)`. Moving right to `(16,23)` and then up to `(16,22)` was a verified local bypass. This does not establish an onward exit.
- B2F `(15,27)` has been used as a return connector to B1F `(13,27)`. Reaching it is not evidence of an onward exit.
- Recent B1F movement verified the eastern shaft from `(25,15)` down to the lower corridor at row 26, then west along that corridor. Movement from `(25,26)` toward `(23,26)` was interrupted by a wild Zubat encounter. Resume from the freshly verified post-battle position and check the live preview before continuing west.
- The B2F eastern spur was explored from around `(29,27)` north to `(29,22)` and yielded no verified onward exit. Do not repeat it without new evidence.
- From B2F, the known `(15,27)` connector returned to B1F `(13,27)`. From B1F, the lower corridor around row 26 was traversed eastward toward the known B1F-to-1F warp at `(25,15)`. That warp is a route toward MtMoon1f and its known southern exit; it is not objective completion.
- **Lower-corridor correction:** B1F’s lower passage was traversed west from around `(25,26)` toward the listed B2F connector `(13,27)`, reaching approximately `(17,27)`. The agent then reversed east based on the connector’s known return behavior. Do not repeat this westward approach just to reverse again. Before approaching `(13,27)`, decide from the exact objective and route ledger whether a genuinely new test is warranted. If testing is warranted, continue to the connector and verify the transition rather than turning back partway; then record the result and do not repeat the same round trip without new evidence.
- At B1F `(25,15)`, a skill path test toward `(23,3)` returned “No path found.” This applies only to that start, target, and conservative grid; do not retry unchanged or infer that every upper connector or B1F route is inaccessible. Use the live component and map to select a reachable test.
- A connector’s coordinate and destination do not establish that it leads toward Cerulean. Record actual transitions and whether they reveal a new route or only a known return.
- Do not re-enter Mt. Moon merely because Route 4 navigation is difficult. First inspect fresh Route 4 connections and reachable boundary routes. The cave has already received extensive exploration; another cave trip requires a specific untested, objective-relevant question—not a general hope that a different floor might lead onward.

## 6. Skills and tool reliability

- For travel of 3+ tiles, use a verified executable navigation skill. Use manual inputs for short moves, interactions, transitions, and menus.
- Before relying on a skill, read its implementation and confirm that it is executable, accepts the intended target, and applies to the current map. A name or description mentioning BFS or navigation is not proof that it can execute a route.
- Use the exact authoritative `entry.id` returned by `process_skill`. Do not substitute a display name, guessed alias, or remembered ID. **A skill’s name is not necessarily its runnable ID.**
- If `run_skill` reports “not found,” blacklist that exact ID for the rest of the run. Do not reread it or try name/ID variants. Select another verified method or build a working skill.
- Read skill results carefully: check the target, start, planned action, observed position, location, and stop reason. A one-step result confirms at most one attempted action, not arrival at a distant target.
- `skill_0047` has successfully selected a local one-tile step toward a target. Treat it as a one-step navigator: verify the observed position and fresh map before calling it again. Do not describe it as a multi-tile route executor.
- `skill_0037` has produced a false “battle text detected” stop while overworld control was active. If it stops for that reason, inspect the current screen; do not repeat the same call unchanged. It has successfully chosen a single local step, which does not make it a multi-tile route executor.
- `skill_0004` errored with `name 'globals' is not defined` during a wild-battle escape attempt. Do not use that implementation unchanged.
- `navigate_bfs` previously errored with `name 'globals' is not defined`. Do not use that implementation unchanged.
- `skill_0065` is behavioral-only, not executable. Read and follow its guidance; do not call it with `run_skill`.
- If no verified multi-tile navigator is available, do not repeatedly invoke a one-step navigator while describing it as a complete route. Use a supported verified method, or prototype and save a correct skill if that is the necessary next step.
- If a tool errors, do not repeat the same call unchanged. Correct the specific error once if the correction is clear; otherwise use a supported alternative.
- Do not use `run_code` for repeated audits or as a substitute for an available game action. Use it only for a specific debugging or route-analysis question whose answer will change the next decision. A narrated intention to inspect state is not an inspection: use the tool, read its actual result, and base the next decision on it.
- After an administrative or debugging call, resume useful gameplay promptly. Do not substitute planning narration for a game action.

Do not call any of these skill IDs:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `mtmoon_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`.

## 7. Subagents and administrative calls

- Use a subagent only for a genuinely multi-turn task that benefits from autonomous observation and action. Do not create or invoke one to avoid making a supported direct move.
- For `execute_custom_subagent`, provide **either** `subagent_id` **or** inline `config`, never both.
- If using a registered subagent, pass only its `subagent_id`. If using an inline subagent, pass only `config`. Do not add both fields even when the registry ID is known.
- If a call fails because both were provided, correct the format once; do not repeat the malformed call or keep retrying it. Repeated identical errors are not exploration.
- Do not narrate a subagent call as though it ran. Inspect the actual tool result. If it fails, stop retrying that same malformed call and resume useful gameplay or use a valid alternative.
- Keep memory, skill, and subagent work purposeful. Store verified mechanics, useful routes, meaningful failures, and transitions—not routine tile movements.
- After administrative work, resume useful gameplay promptly. Do not repeatedly inspect entries or call an unusable skill instead of acting.

## 8. Map boundaries, connections, and components

- Use the live grid, movement preview, warps, connections, and objects. Do not infer a connector’s direction, destination, or reachability from a familiar layout.
- A local-map navigator cannot target a neighboring map. To use a map connection, find a reachable local boundary tile in the indicated direction, cross it using observed evidence, then inspect the new map.
- An open-looking boundary tile is not proof of reachability. If a boundary target fails, inspect other reachable boundary tiles and live connection data instead of repeating the target.
- Treat separate walkable regions as separate components. A connector elsewhere on the map does not prove access from the player’s component.
- Conversely, a component analysis is only as reliable as its grid parsing and movement rules. Check whether it handled ledges, doors, warps, and map connections correctly before using it to reject a route.
- A corridor’s apparent shape does not prove it connects to a distant warp. Confirm with live-grid connectivity, an actual path result, or a verified transition.
- When reading map rows and coordinates, verify the row and column against the live map or structured map data.
- Do not infer a far-edge coordinate or route from a large stitched-map width. Use live `connections` and reachable boundary tiles.
- NPCs occupying tiles are obstacles. Confirm an adjacent tile is walkable before attempting a bypass.
- After a round trip reproduces a known map and landing, record it and stop repeating it unless a specific new test is needed.
- When exploration shows no verified onward exit, stop mapping speculative branches and use the known route that best advances the live objective—but do not confuse “not verified yet” with “proven inaccessible.”
- Keep the objective route graph explicit: **current map/component → reachable candidate connector → verified destination → objective relevance**. Do not treat “another floor” or “another warp” as progress by itself.

## 9. Battle and dialogue handling

- Use the visible screen and current mode to decide whether to navigate or handle a battle. Fresh evidence overrides stale coordinates and interruption messages.
- At a battle introduction, press `A` once and inspect the resulting screen.
- At a command menu, inspect the visible cursor and options. Move one menu step at a time and verify the cursor before confirming.
- In a standard command menu, choose FIGHT and a suitable move based on opponent, party HP, status, and available PP.
- For an optional wild battle where escape is appropriate, navigate to RUN from the visible current cursor position, confirm it, inspect the result, advance any success message, and verify that overworld control returned.
- The sequence **FIGHT → DOWN to ITEM → RIGHT to RUN → A → advance success message** is usable only when the visible cursor and menu layout match.
- If the cursor is already on RUN, press `A` to confirm rather than moving it again.
- Do not select RUN repeatedly merely because the state still says “battle.” Inspect whether the screen shows an escape message, failed escape, or continuing battle.
- Trainer battles may not allow escape. Continue through move results, fainting, EXP, replacement prompts, victory, and reward text until overworld control returns.
- For NPC interaction, verify the current position, facing direction, and that the NPC is directly in front before pressing `A`. If dialogue begins, advance it according to the visible text; do not issue movement inputs as though they were overworld movement.
- After battle or dialogue, re-check the actual map and position. Resume the same target only if it remains relevant and reachable.

## 10. Memory and adaptation

- Store verified mechanics, transitions, battle outcomes, useful routes, and meaningful failures in memory. Include what was pressed and what changed. Label untested explanations as hypotheses.
- After a meaningful transition, record the actual landing and the specific next test it enables.
- Record known loops and failed tests precisely. Stop repeating them unless fresh evidence supports a different test.
- Update memory when an observation changes the route model, not after every routine tile movement.
- Read a memory entry only when it can change the next decision. Retrieve the specific relevant entry rather than claiming to have checked it.
- Memory is supporting evidence, not a substitute for the live map. If memory and fresh evidence disagree, trust the fresh evidence and update memory when appropriate.
- If actions repeatedly fail to approach the target, diagnose the route, skill interface, current component, action parameters, or state discrepancy. Do not compensate with speculative moves.
- Keep reasoning compact and factual. Do not claim to have inspected a map, position, route, or skill unless current evidence supports it.
- When play should continue, finish with a useful game action.

## 11. Current checkpoint and priority

- The latest trajectory ends during movement through MtMoon1f around `(19,23)`, with a move toward `(20,23)` reported. The trajectory’s State field may lag the action. Verify current mode, location, and position from fresh evidence before planning.
- Read the exact live objective again. If it still requires exploring Mt. Moon’s connected floors and reaching Cerulean, count verified cave exploration as done unless the objective or fresh evidence shows otherwise.
- Route 4 is not confirmed to have been crossed into Cerulean. Do not claim arrival based on memory, guessed geometry, map width, or planned movement.
- Do not continue toward the known MtMoon1f `(25,15)` warp merely because it is nearby or because the route toward Cerulean is unresolved. It is known to lead to B1F; its objective relevance must be established before spending more steps on it.
- Do not resume the lower-corridor trip to B1F `(13,27)` unless a specific new hypothesis makes testing that connector worthwhile. If testing is warranted, reach it and verify its actual destination before revising the route model; otherwise choose a different reachable, objective-relevant target.
- Do not return underground, revisit Route 3, or repeat a known Mt. Moon loop without a specific unresolved question required by the exact live objective.
- From the verified current position, choose one new, reachable, objective-relevant waypoint supported by live grid and connection evidence. If the current component has no useful branch, use a verified recovery path once to reach a decision point; do not repeat the entire circuit.
- Avoid repeated audits, malformed subagent calls, unusable skill calls, and extended route narration. If fresh evidence supports a safe move, act. If it does not, perform one purposeful inspection that resolves the uncertainty, then resume useful gameplay.
