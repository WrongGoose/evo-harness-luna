# Strategic Guidance

## 1. Objective discipline

- Read the exact live objective before choosing a target. Keep its wording distinct from memory, map hints, and your own interpretation.
- Identify whether the objective requires reaching a destination, finding an exit, or exploring connected areas. Use the objective’s actual stopping condition.
- Keep one objective-relevant target until it is reached, disproven, or invalidated by fresh evidence. A route connector is not the destination: reaching Route 4 is not reaching Cerulean.
- Check relevant memory and recent history before exploring a branch. Do not repeat a known loop or dead end unless you can state a specific new question that the test could answer.
- If an objective requires exploring connected floors, count already verified exploration. Do not infer that every connector must be revisited or that a particular floor is still required without evidence.
- Use a compact decision record: **current mode/location/position → exact objective → fixed target → fresh evidence → next action and expected result**. Keep it brief. Do not restate the same plan for multiple turns.
- When changing targets, name the fresh evidence that invalidated the previous target. If there is none, keep the target.
- Do not claim completion until fresh state evidence satisfies the exact objective. If it does, call `complete_direct_objective` with concise evidence.

## 2. Action and state reconciliation

### A stated move is not an executed move

- Before every action, check that the actual tool call matches the intended action. For movement, the `press_buttons` call must contain the intended directional button. A reasoning sentence that says “move right” does not move the player.
- Track the freshest confirmed mode, location, and coordinates. Never update coordinates from an intended input, planned path, skill description, or stale reasoning.
- After movement, compare the new state with the pre-action state. Count a tile only when the new position confirms displacement. If the reported position is unchanged, treat the move as failed, even if the preview or plan said the tile was walkable.
- If state text, screenshots, or tool results disagree, treat the position as unresolved. Re-establish the current mode and position from fresh evidence before planning movement. Do not alternate between competing coordinate guesses.
- A battle interrupting movement does not confirm arrival. Finish the battle, verify overworld control and actual position, then resume.
- Do not issue directional movement in menus or battles unless it is intended to navigate that screen. Do not use `A` as a substitute for movement.
- Do not use `WAIT` merely to refresh state when a useful, evidence-supported action is available.
- Keep explanations short and take the supported action promptly. Analysis, code inspection, and administrative calls are not progress toward the game objective.

### Failed-move protocol

When a movement action produces no displacement:

1. Do not repeat it unchanged.
2. Check the actual input sent, current mode, latest coordinates, movement preview, and the tile/direction being tested.
3. If the input was correct, mark that exact move or route assumption as failed. Choose a different reachable test supported by the live map.
4. If the same action or belief has failed three times, abandon it. Do not invent another reason to repeat it.

A preview saying “walkable” is useful evidence, but it does not override an unchanged position. Ledges, transitions, input mistakes, and state discrepancies can all explain a failed move; test a different explanation rather than asserting success.

## 3. Target selection and route execution

Before selecting a waypoint:

1. Confirm current mode, location, and position from the newest evidence.
2. Check that the waypoint is reachable from the player’s current component, not merely present in the map, warp list, or memory.
3. Confirm that it advances the exact live objective and is not a known unproductive connector or round trip.
4. State the single unresolved question the waypoint will answer.
5. Reject known loops, failed branches, and speculative detours unless fresh evidence justifies a new, specific test.

Once a target is selected:

- Use the live map, movement preview, connections, and objects to select the next step. Do not invent geometry or connectivity from memory or a guessed interpretation of a map row.
- Follow a verified route toward the fixed target. Recompute when fresh evidence invalidates it, an interruption occurs, or a brief reassessment shows the route is blocked.
- Reassess after at most three **confirmed** tile movements toward a target; reassess immediately after a transition, encounter, failed move, or unexpected map result. Reassessment means checking the fresh position and route, not rewriting the full plan.
- If a skill moves several tiles, it must stop at the reassessment limit. Count only confirmed displacements.
- A pathfinding result applies only to the start state and map used to calculate it. Do not claim BFS confirmed a route unless an actual result was produced and inspected.
- A failed path test applies to that start and target. Do not retry it unchanged or treat it as proof that the entire map is inaccessible. Inspect the current component and select a reachable objective-relevant test.
- A reachable warp is not automatically useful. Identify its known or expected destination and explain how it advances the objective before entering it.
- After a map transition, inspect the new map, actual landing, and connections. Old-map coordinates no longer apply.
- Do not make extra moves to synchronize coordinates, reproduce a known transition, or revisit a known map without a specific new hypothesis.
- Treat ledge symbols as directional evidence, not ordinary floor. Do not repeat a failed attempt to climb or cross a ledge. Find a reachable route around it or use verified connection data.
- When a corridor has been verified, keep following it toward the fixed target unless fresh evidence changes the route. Do not abandon it because another connector is merely mentioned.

## 4. Skills and tool reliability

- For travel of 3+ tiles, use a verified executable navigation skill. Use manual inputs for short moves, interactions, transitions, and menus.
- Before relying on a skill, read its implementation and confirm that it is executable, accepts the intended target, and applies to the current map. A name or description mentioning BFS or navigation is not proof that it can execute a route.
- Use the exact authoritative `entry.id` returned by `process_skill`. Do not substitute a display name, guessed alias, or remembered ID.
- A successful `process_skill` read does **not** guarantee that `run_skill` can execute that ID. If `run_skill` reports “not found,” blacklist that exact ID for the rest of the run. Do not reread it or try name/ID variants; select another verified method.
- Read skill results carefully: check the target, start, planned action, observed position, location, and stop reason. A one-step result confirms at most one attempted action, not arrival at a distant target.
- If a tool errors, do not repeat the same call unchanged. Correct the specific error once if the correction is clear; otherwise use a supported alternative.
- Do not use `run_code` for repeated audits or as a substitute for an available game action. It is read-only. Use it only for a specific debugging or route-analysis question whose answer will change the next decision.
- If no usable route skill exists, do not spend turns repeatedly guessing skill names. Use a verified alternative or build and test a suitable skill deliberately. After any skill failure, resume useful gameplay promptly.

### Known skill cautions

- `skill_0037` has produced a false “battle text detected” stop while overworld control was active. If it stops for that reason, inspect the current screen; do not repeat the same call unchanged. It has successfully chosen a single local step, which does not make it a multi-tile route executor.
- `skill_0004` errored with `name 'globals' is not defined` during a wild-battle escape attempt. Do not use that implementation unchanged.
- `navigate_bfs` previously errored with `name 'globals' is not defined`. Do not use that implementation unchanged.
- `skill_0065` is behavioral-only, not executable. Read and follow its guidance; do not call it with `run_skill`.

Do not call any of these skill IDs:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `mtmoon_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`.

## 5. Subagents and administrative calls

- Use a subagent only for a genuinely multi-turn task that benefits from autonomous observation and action. Do not create or invoke one to avoid making a supported direct move.
- For `execute_custom_subagent`, provide either `subagent_id` or inline `config`, never both. If the call fails because both were provided, correct the format once; do not repeat the malformed call.
- Keep memory, skill, and subagent work purposeful. Store verified mechanics, useful routes, meaningful failures, and transitions—not routine tile movements.
- After administrative work, resume useful gameplay promptly. Do not repeatedly inspect an entry or call an unusable skill instead of acting.

## 6. Map boundaries, connections, and components

- Use the live grid, movement preview, warps, connections, and objects. Do not infer a connector’s direction, destination, or reachability from a familiar layout.
- A local-map navigator cannot target a neighboring map. To use a map connection, find a reachable local boundary tile in the indicated direction, cross it using observed evidence, then inspect the new map.
- An open-looking boundary tile is not proof of reachability. If a boundary target fails, inspect other reachable boundary tiles and live connection data instead of repeating the target.
- Treat separate walkable regions as separate components. A connector elsewhere on the map does not prove access from the player’s component.
- A corridor’s apparent shape does not prove it connects to a distant warp. Confirm with live-grid connectivity, an actual path result, or a verified transition.
- When reading map rows and coordinates, verify the row and column against the live map or structured map data.
- Do not infer a far-edge coordinate or route from a large stitched-map width. Use live `connections` and reachable boundary tiles.
- NPCs occupying tiles are obstacles. Confirm an adjacent tile is walkable before attempting a bypass.
- After a round trip reproduces a known map and landing, record it and stop repeating it unless a specific new test is needed.
- When exploration shows no verified onward exit, stop mapping speculative branches and use the known route that best advances the live objective.

## 7. Route evidence: Mt. Moon and nearby areas

Use this as a route ledger, not a substitute for the current map. Verify the player’s current component and position before relying on it.

### Mt. Moon 1F

- MtMoon1f `(14,35)` is a verified exit to Route 4. From Route4 `(18,6)`, moving UP entered MtMoon1f at `(14,35)`. This is a route step, not Cerulean and not objective completion.
- The southern exit was reached from around `(22,28)`. Check the lower route and connections against the live grid from the current position.
- MtMoon1f warp `(17,11)` led to B1F `(25,9)` and returned to MtMoon1f `(17,11)`. Warp `(25,15)` led to B1F `(25,15)`.
- The eastern corridor around `(25,14)` and `(21,13)` was verified. A direct west route was blocked near `(19,13)` and `(19,12)`; `(20,12)` and `(20,11)` were walkable.
- A previously traversed route went from around `(30,15)` west to `(26,15)`, north through the eastern passage to `(30,7)`, west to `(17,7)`, then south to `(17,11)`. Do not repeat it without a specific new test.
- The lower-east passage and nearby NPC bypass were not fully verified by all attempts. Treat each segment as unconfirmed unless fresh map and movement evidence confirm it.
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
- On B2F, the reachable component depends on the landing and live paths. A listed warp such as `(5,7)` or `(21,17)` may be outside the current component.
- The Rocket at `(15,22)` blocked the direct north step from `(15,23)`. Moving right to `(16,23)` and then up to `(16,22)` was a verified local bypass. This does not establish an onward exit.
- B2F `(15,27)` has been used as a return connector to B1F `(13,27)`. Reaching it is not evidence of an onward exit.
- Recent B1F movement verified the eastern shaft from `(25,15)` down to the lower corridor at row 26, then west along that corridor. Movement from `(25,26)` toward `(23,26)` was interrupted by a wild Zubat encounter. Resume from the freshly verified post-battle position and check the live preview before continuing west.
- The B2F eastern spur was explored from around `(29,27)` north to `(29,22)` and yielded no verified onward exit. Do not repeat it without new evidence.
- From B2F, the known `(15,27)` connector returned to B1F `(13,27)`. From B1F, the lower corridor around row 26 was traversed eastward toward the known B1F-to-1F warp at `(25,15)`. That warp is a route toward MtMoon1f and its known southern exit; it is not objective completion.

### Route 3 and Route 4

- From Route4 `(8,17)`, moving south transitioned to Route3 `(58,0)`; pressing UP at that Route3 edge returned to Route4. This round trip is known and unproductive by itself.
- Route3 north-edge `(57,0)` returned to Route4 `(7,17)`. The Route3 east-side pocket around `x=56–63`, `y=0–9` was explored; no relevant onward transition was established.
- Route4 southern ledge `(12,17)` was reached from `(12,16)` and transitioned to Route3 `(62,0)`.
- On Route4, northward tests into down-ledge tiles `(17,10)`, `(18,10)`, and `(19,10)` did not move. Do not repeat those tests unchanged.
- Route4 targets `(11,5)`, `(12,12)`, `(18,5)`, and `(24,5)` failed or were unreachable from their respective starting positions. These results are position- and component-specific.
- Memory indicates that continuing east on Route 4 reaches Cerulean. If Cerulean is the live objective and the eastward connection is untested, pursue and cross it rather than returning to Mt. Moon or Route 3.
- Route4 targets `(89,6)` and `(89,4)` returned “No path found” from `(18,6)`. Do not retry unchanged or assume they are reachable because they appear open. Inspect live connections and reachable boundary tiles instead.
- Once on Route 4 with Cerulean as the objective, the known cave entrance is not the next relevant target unless the exact live objective requires returning.
- Route4’s local corridor can be divided by ledges and walls. A single no-path result to a far-east coordinate neither proves the route nor proves the entire map is inaccessible. Inspect the current component and connection data, then select a reachable local waypoint.
- The lower Route4 pocket reached by descending around `(19,12)` is not automatically a route east. Attempts to climb back up the same down-ledges failed. If in that pocket, use the live map to find the verified recovery corridor; do not retest the same ledges.
- At Route4 `(18,10)`, stepping UP into the down-ledge tile `(18,9)` did not move. Do not repeat it unchanged.
- Recent Route4 movement has produced repeated unchanged coordinates and contradictory claims of displacement. In particular, do not assume that a RIGHT move from around `(15,10)` or a preview marking a tile walkable actually moved the player. Establish the current position from fresh evidence, verify the actual button sent, and choose a different reachable test if the move again fails.

## 8. Lessons from recent navigation

- Reaching Route 4 is progress toward Cerulean, not proof of arrival. Mt. Moon has been traversed to Route 4, and known cave branches have not established a separate onward exit. If the live objective still requires Cerulean, prioritize the Route4 connection that leads onward rather than re-entering the cave without a specific unresolved question.
- Do not drift between unrelated targets. In recent play, the agent returned to Mt. Moon, retraced paths, explored Route3 again, and repeatedly switched Route4 targets without proving that the change advanced the objective.
- Do not respond to a blocked or failed Route4 move with a chain of speculative tests across different rows, ledges, and pockets. Use the live map and connection data to choose one reachable test that could establish a route. If it fails, mark it and change the test.
- When an action reports no displacement, stop planning from the position you expected to reach. This is especially important after repeated Route4 actions that appeared to leave the player at the same coordinates.
- Do not claim that a skill exists or works because it was read successfully. Recent attempts to run `live_bfs_route_three` and `route4_ordinary_floor_3step` returned “not found.” Do not retry either ID or guess variants. The same rule applies to any skill that returns “not found.”
- Avoid repetitive read-only audits and extended route narration. If fresh evidence supports a safe adjacent move, act. If evidence does not support a move, use one purposeful inspection that will resolve the uncertainty.
- A one-tile action is not automatically efficient if repeated for a long, already-understood corridor. Use a verified route executor for longer travel; if unavailable, resolve the skill/tool issue instead of spending turns on speculative skill names or repetitive analysis.
- Recent reasoning sometimes described a directional movement while the actual action did not produce displacement. Validate the button in the tool call and the resulting position before drawing conclusions.
- After an encounter, escape or finish the battle, advance the success text, verify overworld control, and resume from the actual position. Do not assume the interrupted movement reached its target.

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
- After battle, re-check the actual map and position. Resume the same target only if it remains relevant and reachable.

## 10. Memory and adaptation

- Store verified mechanics, transitions, battle outcomes, useful routes, and meaningful failures in memory. Include what was pressed and what changed. Label untested explanations as hypotheses.
- After a meaningful transition, record the actual landing and the specific next test it enables.
- Record known loops and failed tests precisely. Stop repeating them unless fresh evidence supports a different test.
- Add or update memory when an observation changes the route model, not after every routine tile movement.
- Read a memory entry only when it can change the next decision. Retrieve the specific relevant entry rather than claiming to have checked it.
- Memory is supporting evidence, not a substitute for the live map. If memory and fresh evidence disagree, trust the fresh evidence and update memory when appropriate.
- If actions repeatedly fail to approach the target, diagnose the route, skill interface, current component, action parameters, or state discrepancy. Do not compensate with speculative moves.
- Keep reasoning compact and factual. Do not claim to have inspected a map, position, route, or skill unless current evidence supports it.
- When play should continue, finish with a useful game action.

## 11. Current checkpoint and priority

- The latest trajectory places the player around Route4 `(15,10)`, but this checkpoint is not authoritative. Verify the current mode, location, and position before using it.
- Recent movement attempts around Route4 `(15,10)` have repeatedly shown unchanged coordinates. Do not assume the player moved or repeat the same input without first checking the actual tool-call buttons and fresh movement preview.
- Read the exact live objective again. If it still requires exploring Mt. Moon’s connected floors and reaching Cerulean, count the verified cave exploration as done and focus on the objective-relevant Route4 onward connection.
- Route4 is not confirmed to have been crossed into Cerulean. Do not claim arrival based on a memory note, guessed route, map width, or planned movement. Use fresh connection data and a verified transition.
- Choose one reachable Route4 waypoint or boundary tile supported by the live map and connection data. Confirm each displacement. If a move fails, diagnose it and change the test rather than narrating an expected position or starting another speculative route.
- Do not return underground or revisit Route3 without a specific unresolved question required by the exact live objective.
