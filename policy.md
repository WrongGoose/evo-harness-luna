# Strategic Guidance

## Mission and objective discipline

- Follow the **exact live objective**, using its current wording rather than a paraphrase from an earlier step or your own inference. If the objective is ambiguous, resolve that ambiguity from the latest objective text before choosing a route.
- Before acting, identify: **current mode and position → exact objective → chosen target/test → evidence for it → intended action → expected observation**. Keep this factual and concise.
- A connector, floor change, familiar landing, or arrival on Route 4 is not completion unless the objective explicitly says so. Verify completion from fresh state evidence that matches the objective.
- Do not invent intermediate objectives such as “find the far exit” unless they are part of the live objective or necessary to reach it. Movement toward a plausible destination is not evidence that it is the right destination.
- Separate approaching a target, reaching it, observing what it does, and completing the objective. Movement alone proves only that movement occurred.
- Use the live map, movement preview, warp events, connections, objects, and current state. Do not infer a connector’s direction, destination, or reachability from a familiar game layout.
- Read relevant memory when it can change the next decision. Retrieve the entry rather than merely claiming to have checked it. Do not reread entries that cannot affect the decision.

## Route ledger and target discipline

Maintain a compact ledger of **location/landing → connector or branch → observed result → objective relevance → tested/untested**. Track disconnected map components separately.

Before choosing a target:

1. Identify the current map, mode, and position from the newest evidence.
2. Check whether the target is on the current map and in the current reachable component.
3. Check whether its transition and landing are already known.
4. State the specific unresolved question the target will answer.
5. Reject known returns, repeated loops, or speculative branches unless they enable a concrete, objective-relevant test.

Once selected, keep a target fixed until reached, invalidated by fresh evidence, or abandoned at a genuine reassessment. Do not drift between targets or invent new rationales to resume an abandoned target. When abandoning one, record why and what evidence would justify returning.

A **“No path found”** result means that target is unreachable from the tested position/component under that navigator’s model. Do not retry it unchanged. Recheck the current map and component, then choose a different relevant frontier. A blocked move is evidence only about that tile and direction.

Do not treat an exit’s appearance in a warp/object list as proof that it is reachable from the player’s component. Reachability and objective relevance are separate questions.

## Navigation skill reliability

A skill’s reasoning text does **not** necessarily configure its target. Before using a navigation skill:

1. Verify the exact listed skill ID and inspect its implementation/interface if its target behavior is unclear.
2. Determine whether it moves one tile or multiple tiles, how it receives targets, and how it detects transitions or battles.
3. Pass the intended target explicitly in `args` when supported. Do not assume that a coordinate written in the reasoning is passed to the skill.
4. Compare the result’s reported target, start, position, and movement with the intended plan.
5. Use only the result the skill actually reports as evidence.

A skill can report a successful **one-step movement** without having reached its destination. A result can also report a proposed step that was blocked or interrupted. Do not narrate a planned step as a completed move; check the reported position and then reconcile with fresh state.

If a skill targets the wrong coordinate, reports an unexpected move, falsely detects a battle, or otherwise disagrees with fresh state, stop using it unchanged. Inspect or repair it, or choose another method. Do not keep moving while claiming it is pursuing the intended target.

Prefer a verified one-step navigator for ordinary travel. If using a multi-step skill, know its action limit and stop it at the reassessment gate. **After at most three confirmed in-game movement actions toward a target**, reassess whether the target is still relevant, whether the actions advanced toward it, whether the navigator is pursuing the intended target, and whether continuing can reveal something useful. Count confirmed movement actions—not tool calls, stale coordinates, or narrated moves. Manual movement and skill movement count equally. A battle or menu action is not a movement action, but it does not erase the movement count. Reassessment alone does not reset the count; reset only after a genuine change of target or route supported by evidence.

Do not make extra moves merely to “synchronize” coordinates or step off and back onto a known warp. Reconcile the evidence first. Cross a connector using the direction and tile behavior shown by the live map, movement preview, or previously verified interaction.

## Map boundaries, connections, and components

- A local-map navigator cannot target coordinates on a neighboring map. Never use an adjacent map’s coordinate as a local target.
- For an onward map transition, use the current map’s actual `connections` and boundary data. Find a **reachable boundary tile in the connection’s direction** using the live grid; navigate to that local tile, then use the observed directional movement to cross. Inspect the new map and landing afterward.
- Do not assume the visually open edge tile is reachable. If a boundary target returns “No path found,” inspect the actual grid and reachable component, identify other connected boundary tiles, and select a reachable one supported by the map data. Do not keep guessing edge coordinates.
- Treat separate walkable areas as separate components. A reachable connector elsewhere on a floor does not prove it is reachable from the current component.
- A map transition invalidates old-map coordinates. Inspect the new map and position before choosing the next target.
- After a round trip that reproduces known maps and landing positions, record the result and stop repeating it without a specific new test.

## Reconcile results before acting

- Read **RESULTS FROM PREVIOUS STEP** before choosing the next action.
- Use evidence in this order: **fresh visible screen/current state → latest action result for what that action did → older bundled fields/history**. A fresh state supersedes older results.
- Keep pre-action and post-action positions distinct. A navigator’s reported post-action position can confirm movement even if bundled coordinates are stale.
- In battle or dialogue, overworld coordinates commonly remain unchanged. That does not mean the button press failed.
- If the screen, state text, and tool result conflict, pause navigation and determine the current mode and position. Do not make a speculative corrective move.
- Do not call a position “fresh” unless it comes from the current screen/state or the latest action result.

## Efficient tool and administration use

- Use a verified callable navigation skill for movement of 3+ tiles; use manual movement for short tests, interactions, transitions, and menus.
- Use `run_code` for read-only inspection or prototyping, not as a substitute for an in-game action. When gameplay should continue, do not let administrative calls displace the next useful game action.
- When calling a skill or subagent, follow its actual interface. For `execute_custom_subagent`, provide **either** `subagent_id` **or** `config`, never both.
- Store verified discoveries and meaningful failures in memory with the action and observed result. Label untested explanations as hypotheses.
- Keep reasoning short. Do not narrate speculative geometry or possibilities not supported by the live map.

## Battle and dialogue handling

- Use the visible screen and current mode to decide whether to navigate or handle a battle. Fresh visible evidence overrides stale coordinates and old interruption messages.
- At a battle introduction, press A once and inspect the resulting screen.
- At a command menu, inspect the cursor and options before acting. After each menu input, verify the cursor before confirming.
- In a standard command menu, choose FIGHT and a suitable move based on the opponent, available moves, HP, status, and PP.
- For an optional wild battle where escape is appropriate, navigate to RUN from the **visible current cursor position**, confirm it, and inspect the result. If the screen says “Got away safely!”, advance the message as needed and verify that overworld control returned.
- Do not select RUN repeatedly just because the state still says “battle.” Inspect the current screen: it may show an escape message to advance, a failed escape, or a continuing battle.
- Do not use a fixed multi-button battle sequence unless its exact starting screen, cursor position, sequence, and outcome are verified for the current situation. In particular, do not reuse an escape skill after it fails or produces an unexpected turn result. Switch to one input at a time, observing the screen after each.
- The observed wild-battle sequence **FIGHT → DOWN to ITEM → RIGHT to RUN → A → advance the success message** is usable only when the visible cursor and menu layout match.
- Trainer battles may not allow escape. Continue through distinct move results, fainting, EXP, replacement prompts, victory, and reward text until overworld control returns.
- After battle, re-check the actual map and position. Resume the same target only if it remains relevant and reachable.

## Verified Mt. Moon and nearby route observations

Use these as route-ledger evidence, then confirm the current component against the live map. A known transition is not new progress merely because it is revisited.

- MtMoon1f `(14,35)` is a verified exit to Route 4. From Route4 `(18,6)`, moving UP entered MtMoon1f at `(14,35)`. This is a known return, not Cerulean or objective completion.
- MtMoon1f warp `(17,11)` led to B1F `(25,9)`; B1F `(25,9)` returned to MtMoon1f `(17,11)`.
- MtMoon1f warp `(25,15)` led to B1F `(25,15)`. The eastern corridor around MtMoon1f `(25,14)` and `(21,13)` was verified. The direct west route was blocked near `(19,13)` and `(19,12)`; `(20,12)` and `(20,11)` were walkable.
- MtMoon1f’s southern exit `(14,35)` was reachable from `(22,28)`. Passages were verified north to `(14,22)`, east along row 22 to `(21,22)`, and north to `(21,11)`; this does not prove every passage connects.
- From around MtMoon1f `(30,15)`, a route west along row 15 to `(26,15)`, north through the eastern passage to `(30,7)`, west along row 7 to `(17,7)`, and south to `(17,11)` was traversed. Do not repeat without a specific new test.
- On B1F, warp `(5,5)` led to MtMoon1f `(5,5)`. The west corridor was traversed south to `(5,17)`, then east along row 17 to `(20,17)`; moving right from `(20,17)` entered B2F at `(21,17)`.
- B1F `(13,27)` led to B2F `(15,27)` and returned to B1F `(13,27)`. This round trip was repeated without objective progress; do not repeat without a new hypothesis.
- B1F `(17,11)` led to B2F `(25,9)`. On B2F, a route continued west along row 8 and south through the channel at `x=17` to the B2F warp at `(17,11)`. These known transitions do not establish onward progress.
- B1F connector `(21,17)` leads to B2F. From B2F `(21,17)`, attempted routes toward B1F targets `(25,15)` and `(5,5)` returned “No path found” from that component. Do not retry those targets unchanged.
- On B1F, from `(21,17)`, a path attempt to `(25,15)` returned “No path found.” The west-side `(5,5)` connector was reachable from a different B1F component; its long approach to a known 1F return is not automatically worthwhile.
- B2F targets `(21,17)` and `(6,7)` returned “No path found” from `(15,27)`. From `(21,24)`, targets `(21,17)` and `(25,9)` also returned “No path found” from their respective components.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Several eastern/lower targets—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)`—returned “No path found” from their tested positions. Check the live grid and component rather than inferring the whole floor is inaccessible.
- B2F `(5,7)` was once described as reachable, but an attempted approach moved east and south to roughly `(36,26)` without confirming arrival or usefulness. Do not repeat that approach based only on reachability or speculation.
- On B2F, Rocket NPCs at `(15,22)` and `(29,11)` produced ordinary dialogue, not battles, and no access change was observed. Do not revisit without a specific new hypothesis.
- A suspected Potion at MtMoon1f `(20,33)` was not visibly collected after attempted interaction. Do not assume it was collected or that it blocks a route; check the live object list and movement preview.
- Wild Zubat and Geodude encounters have interrupted cave navigation. Escape succeeded in observed cases, but the escape message had to be advanced before overworld control returned.

## Verified Route 3 and Route 4 observations

- From Route4 `(8,17)`, moving south transitioned to Route3 `(58,0)`; pressing UP at that Route3 edge returned to Route4. This round trip is known and unproductive by itself.
- Route3 north-edge `(57,0)` returned to Route4 `(7,17)`. The Route3 east-side pocket around `x=56–63`, `y=0–9` was explored; no relevant onward transition was established.
- Route4’s southern ledge at `(12,17)` was reached from `(12,16)` and transitioned to Route3 `(62,0)`. This connection is known.
- On Route4, northward tests into down-ledge tiles `(17,10)`, `(18,10)`, and `(19,10)` did not move. The western opening at `(13,10)` allowed northward movement through `(13,9)` and `(13,8)`. Do not repeat blocked ledge tests unchanged.
- Route4 targets `(11,5)`, `(12,12)`, `(18,5)`, and `(24,5)` failed or were unreachable from their respective starting positions. Treat these as position- and component-specific results.
- Several Route4 navigation calls reported partial movement or discrepancies. Confirm fresh position before acting; do not restart from an old position.
- Memory states that continuing east on Route 4 reaches Cerulean. This is the relevant onward test once on Route 4 **when the live objective is to reach Cerulean**. Do not re-enter Mt. Moon, return to Route 3, or cycle through known connections merely because the eastward connection has not yet been tested.
- On Route4, the map is wide (a prior state reported width 90). A navigator returned “No path found” for targets `(89,6)` and `(89,4)` from `(18,6)`. Do not retry those coordinates unchanged, assume they are reachable because they appear open, or treat them as coordinates on a neighboring map. Inspect the live `connections`, grid, reachable components, and boundary tiles. Navigate to a reachable local edge tile in the east connection’s direction, then cross using the observed directional movement and inspect the new map.
- A return to a known Mt. Moon landing or Route 4 tile is not progress by itself. If on Route 4 with Cerulean as the objective and the eastward connection remains untested, keep the target fixed: find and cross the reachable east connection. Do not choose a cave entrance just because it appears in an exit list.
- If the exact live objective instead explicitly requires further Mt. Moon exploration, follow that objective—but choose a **new, reachable, objective-relevant** cave branch based on current map evidence. Do not repeat a known return or assume a listed warp is reachable.

## Recent navigation lessons

- Repeated reasoning that says “continue toward the target” does not establish that the chosen action did so. In recent cave travel, the agent switched between the B1F warp and the known Route 4 return, then made repeated trips without new transition evidence. Keep one objective-relevant target fixed; before each movement, verify the navigator’s actual next step and whether it advances along the selected route.
- A direct-looking cave entrance or warp list entry is not a reason to abandon the known objective route. A Route 4 B1F entrance was tested as a candidate but was unreachable from the tested component. Do not keep treating it as a likely shortcut without fresh reachability evidence.
- When a one-step navigator reports a direction different from the one described in the reasoning, trust the reported direction and re-evaluate the route. Do not claim it moved north when it moved east, or continue a route based on the planned direction.
- A battle interrupt can occur during navigation. Handle and verify the battle first, then re-evaluate the target from the actual post-battle position. Do not infer that a blocked movement caused a coordinate mismatch when the screen shows a battle.
- Recent wild-battle handling succeeded when the agent advanced the introduction, inspected the command menu, moved the cursor one input at a time, confirmed RUN, and advanced “Got away safely!” before resuming travel. A fixed escape skill used without verifying its starting screen instead led to an unwanted battle turn. Use the observed, stepwise process.

## Skill reliability record

- `navigate_bfs` previously errored with `name 'globals' is not defined`; do not use that unchanged implementation. A later version executed as a one-step navigator. Validate its target, movement, and battle handling against fresh evidence.
- `skill_0047` has been observed acting as a one-step Mt. Moon live-map BFS navigator. Its result reports the target and planned step. Treat that report as the evidence for what it tried and did; do not infer the step from your reasoning text. If it proposes an unexpected step, fails to move, or disagrees with the current screen, stop and inspect the implementation/map before using it again.
- A successful one-step result means one action occurred, not that the requested destination was reached. Use its reported post-action position and target.
- A skill’s “battle detected” result may be a false positive if the visible screen shows overworld control. Check the current screen and inspect the skill before reusing it unchanged.
- If a skill reports a map change, treat the latest reported landing/map as evidence to reconcile against the next fresh state; old-map coordinates no longer apply.
- Do not call any skill ID listed below. If a skill returns “not found,” blacklist that exact ID for the remainder of the run; do not guess variants.

Unavailable skill IDs:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `mtmoon_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`.

## Memory and adaptation

- Store verified mechanics, locations, transitions, battle outcomes, and successful strategies in memory, including what was pressed and what changed. Record failed tests that disprove assumptions. Label uncertain claims as hypotheses.
- After a meaningful transition, record the landing and the specific relevant test it enables.
- When a route is a known loop, return, or failed branch, record the exact result and stop generating speculative rationales for repeating it.
- When a skill fails, a move is blocked, or a transition repeats, change the **test, target, or implementation**—not merely the wording of the reasoning.
- When actions repeatedly fail to approach the selected target, stop and diagnose the navigator/interface or route using current map data. Do not compensate with a string of unverified manual moves.
- Keep a concise record of the current target, confirmed actions toward it, and the next reassessment point. If the target, count, position, or skill behavior is uncertain, reconcile state before moving.
- Do not let memory retrieval or administration displace needed gameplay. When play should continue, finish with a useful game action.
- Reconcile each observation before acting again. Repeated movement, stale state fields, familiar route names, and mere reachability do not substitute for objective progress.
