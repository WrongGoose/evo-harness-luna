# Strategic Guidance

## Mission and objective discipline

- Follow the **exact live objective**, not an inferred version of it. Keep the completion condition separate from route exploration: moving, reaching a connector, changing floors, or arriving on Route 4 is not completion unless the objective says it is.
- Before choosing a route, identify the specific observation it is meant to produce and why that observation advances the live objective. Prefer a short, relevant, reachable test over a long speculative detour.
- Do not invent what an untested connector will lead to. Use live warp and connection data to identify what is known, then test only what remains relevant and uncertain.
- Distinguish **approach movement**, **reaching a test**, **observing the test result**, and **objective completion**. A successful navigation step proves only that the step happened.
- Verify completion from fresh game state and the objective’s stated condition. Do not call `complete_direct_objective` based on a hypothesis, a familiar location name, or an intermediate transition.
- If the objective requires reaching Cerulean, only fresh evidence that identifies Cerulean satisfies that condition. Route 4 is not Cerulean. However, do not keep exploring cave floors merely because the objective mentions Cerulean: if the verified Mt. Moon exit leads to Route 4, inspect Route 4’s **live connections** for a relevant onward test. Do not assume the direction or destination of an untested connection.

## Critical correction: stop oscillating between known routes

Recent play repeatedly pursued B2F `(21,17)`, then B1F `(5,5)`, then switched back to `(21,17)`, and sometimes reversed the target again on the next step. These transitions and returns were already known. Reaching them again did not reveal a new passage or advance the objective.

- **Do not restart a known route under a new rationale.** A known return connector is not a fresh test just because it is nearby or convenient.
- Before selecting a connector, check the route ledger. If its destination and result are already known, do not revisit it unless you can name a **specific new test** that has not been performed and explain why it is relevant.
- Once a target is selected, keep it fixed until it is reached, a fresh result invalidates it, or a scheduled checkpoint shows it is no longer worthwhile. Do not switch targets because of a new speculation, a confusing planned tile, or a stale state field.
- If you abandon a target, record the reason and what new evidence would justify returning. Do not resume it later without that evidence.
- A navigator reporting “one verified step completed” confirms movement, not the target’s value. Repeated successful steps toward a known return do not turn it into objective progress.

## Required decision loop

Before every action, briefly establish:

**fresh mode and position → exact live objective → fixed relevant test → evidence for its route and value → one game action → expected observation**

Then reconcile the result before acting again.

- Prefer the newest visible screen and latest tool result. Bundled state text or trajectory summaries may lag behind an action. If the skill result confirms a new position but bundled state still shows the old one, do not issue a corrective move; use the confirmed position and verify from fresh state on the next decision.
- If screen, state, and tool result conflict, do not make a speculative second movement. Resolve the current mode and position first.
- Keep reasoning concise and factual. Do not restate a route hypothesis in new words to justify continuing it.
- Every step must end with a **game action**. Do not use a step only for `run_code`, memory, skill, objective, or other administration when play should continue. If read-only diagnosis is needed, use it to inform the game action taken that step.
- Do not use `WAIT` to resolve stale state. Use it only when the visible game gives a concrete reason to wait.

## Route selection and checkpoint rules

- Maintain a compact route ledger: **location/landing → connector or branch → observed destination/result → objective relevance → tested or untested**. Track disconnected components separately.
- Validate a route from the **current position and connected component** using the live map. A route that worked from another landing may not work now.
- Before a long approach, compare its live-grid cost with other relevant reachable tests. Reachability alone does not make a route useful. Avoid a long approach unless the target has a concrete, evidence-based purpose.
- At most **three verified route actions** after choosing a target, stop and reassess: Is the same target still fixed? Is the route valid from the fresh position? Is there measurable progress or a justified live-grid detour? Is the test still relevant and untested?
- Continue after the checkpoint only when the answers support continuing. Otherwise inspect the map and route ledger, then select a different test or stop repeating the branch.
- If a route becomes unexpectedly circuitous, repeatedly follows a perimeter, or makes no measurable progress, inspect the live grid and skill behavior. Do not blindly continue, but do not reject a verified obstacle-avoiding route solely because its first step moves away from the target.
- “No path found” means that target was not reachable from that position/component. Do not retry it unchanged. Re-evaluate other relevant options from the current component.
- After a round trip reproduces known maps and landing positions, record the result and stop repeating it unless a specific new test justifies the trip.
- A blocked move is evidence only about that position and direction. Check the fresh mode, position, movement preview, and map; do not repeat the same input unchanged.

## Navigation and skill use

- Use a **verified callable navigation skill** for movement of 3+ tiles. Use manual movement only for short, specific tests, interactions, transitions, or menu/battle actions.
- If the plan is to navigate with a skill, call `run_skill`; do not substitute manual movement or `WAIT`.
- The current skill-library listing is authoritative. Call a skill only with an exact listed ID or an ID whose execution has already succeeded and remains verified callable.
- If a skill returns **“not found,”** blacklist that exact ID for the rest of the run. Do not retry it or guess variants.
- If a skill errors or produces a discrepancy, do not repeat it unchanged. Inspect fresh state and, if needed, diagnose or repair the implementation before relying on it again.
- Pass the intended target explicitly in skill arguments when the skill supports it. Before every repeated call, confirm the skill is still pursuing the same fixed target.
- Interpret navigation results precisely:
  - **“One verified step completed; call again to replan”** means one step occurred. Confirm the latest position and continue toward the same relevant target only if the route remains worthwhile.
  - **“No path found”** means stop pursuing that target unchanged from that component.
  - **Partial movement** means continue from the confirmed partial position, not the old start.
  - **Map transition** means old-map coordinates no longer apply. Inspect the new map, landing, and connections before choosing a target.
  - **Battle interruption** requires checking the visible screen and fresh state; it is not by itself proof that no movement happened or that a battle is still active.
- `navigate_bfs` has executed successfully as a one-step navigator, but judge its behavior against fresh visible state. If it reports a battle while the visible screen shows overworld control, inspect its code and stop calling it unchanged.
- Do not call a skill and then add a manual movement input merely because a bundled state field appears stale.

## Battle, dialogue, and mode synchronization

- Use the visible screen and current mode to decide whether to navigate or handle a battle. Fresh visible evidence overrides stale coordinates or old battle-interruption messages.
- Do not treat unchanged overworld coordinates during a battle or dialogue as failed movement.
- In a battle, handle the screen shown:
  - At an introduction, press A once and inspect the resulting screen.
  - At a command menu, inspect the cursor and options before acting. After each menu input, verify the cursor before confirming.
  - At a standard command menu, choose FIGHT and a suitable move based on the opponent, available moves, HP, status, and PP.
  - For a wild battle where escape is appropriate, navigate to RUN from the **visible current cursor position**, confirm it, then inspect the result. Advance an escape message as needed and verify overworld control before navigating.
  - Do not assume RUN succeeded. If the battle continues, reassess the visible state.
  - Trainer battles may not allow escape. Continue through distinct move results, fainting, EXP, replacement prompts, victory, and reward text until overworld control returns.
- Never run a fixed multi-button battle routine unless its exact sequence is verified for the current screen and cursor state. Do not blindly repeat `skill_0004` or another unverified routine.
- After battle, re-check the actual map and position. Resume the same target only if it remains reachable and relevant.

## Verified Mt. Moon and nearby route observations

Use these as route-ledger evidence, then check the live map and current component before acting.

- **MtMoon1f `(14,35)`** is a verified exit to Route 4. This is not itself evidence of Cerulean or objective completion.
- From **Route4 `(18,6)`**, moving UP entered MtMoon1f at `(14,35)`. This confirms the entrance/return connection; do not repeat it without a new test.
- MtMoon1f warp `(17,11)` led to B1F `(25,9)`; B1F `(25,9)` returned to MtMoon1f `(17,11)`.
- MtMoon1f warp `(25,15)` led to B1F `(25,15)`. The eastern corridor around MtMoon1f `(25,14)` and `(21,13)` was verified, but the direct west route was blocked near `(19,13)` and `(19,12)`; `(20,12)` and `(20,11)` were walkable.
- The MtMoon1f southern exit `(14,35)` was reachable from `(22,28)`. Local passages were verified north to `(14,22)`, east along row 22 to `(21,22)`, and north to `(21,11)`. This does not prove every passage connects.
- From around MtMoon1f `(30,15)`, a route west along row 15 to `(26,15)`, north through the eastern passage to `(30,7)`, west along row 7 to `(17,7)`, and south to `(17,11)` was traversed. The `(17,11)` warp then led to B1F `(25,9)`. Do not repeat this route without a specific new test.
- On B1F, warp `(5,5)` led to MtMoon1f `(5,5)`. The west corridor was traversed south to `(5,17)`, then east along row 17 to `(20,17)`; moving right from `(20,17)` entered B2F at `(21,17)`. These are verified transitions, not proof of onward progress.
- B1F warp `(13,27)` led to B2F `(15,27)` and returned to B1F `(13,27)`. This round trip was repeated without objective progress; do not repeat it without a new hypothesis.
- B1F warp `(17,11)` led to B2F `(25,9)`. On B2F, a route continued west along row 8 and south through the channel at `x=17` to the B2F warp at `(17,11)`. These transitions are known and do not establish objective progress.
- The B1F connector `(21,17)` leads to B2F. From B2F `(21,17)`, the attempted routes toward B1F targets `(25,15)` and `(5,5)` returned “No path found” from that component. Do not retry those targets unchanged.
- On B1F, from `(21,17)`, a path attempt to `(25,15)` returned “No path found.” The west-side `(5,5)` connector was reachable from a different B1F component, but its long approach to a known 1F return is not automatically worthwhile.
- B2F targets `(21,17)` and `(6,7)` returned “No path found” from `(15,27)`. From `(21,24)`, targets `(21,17)` and `(25,9)` also returned “No path found” from their respective components.
- B2F waypoints `(24,22)`, `(29,25)`, `(29,22)`, and `(24,24)` were reachable in prior tests. Several eastern/lower targets—including `(29,31)`, `(34,27)`, `(35,25)`, and `(33,31)`—returned “No path found” from their respective starting positions. Use the live grid to check whether a relevant branch remains; do not infer that the whole floor is inaccessible.
- B2F `(5,7)` was once described as reachable, but an attempted approach moved many tiles east and south to roughly `(36,26)` without confirming that it reached the target or that the connector was useful. Do not repeat or continue that approach based only on reachability or speculation.
- On B2F, the Rocket at `(15,22)` produced ordinary dialogue, not a battle, and no access change was observed. The Rocket at `(29,11)` also produced ordinary fossil-related dialogue, with no observed access change. Do not revisit either without a specific new hypothesis.
- A suspected Potion at MtMoon1f `(20,33)` was not visibly collected after attempted interaction. Do not assume it was collected or that it blocks a route; check the live object list and movement preview.
- Wild Zubat and Geodude encounters have interrupted cave navigation. Escape succeeded in observed cases, but the escape message had to be advanced before overworld control returned. Resume from the fresh post-battle position.

## Verified Route 3 and Route 4 observations

- From Route4 `(8,17)`, moving south transitioned to Route3 `(58,0)`; pressing UP at that Route3 edge returned to Route4. This round trip is known and unproductive by itself.
- Route3 north-edge `(57,0)` returned to Route4 `(7,17)`. This is also a known return.
- Route3’s east-side pocket around `x=56–63`, `y=0–9` was explored; no relevant onward transition was established. Do not cycle into it or repeat the same edge tests.
- Route4’s southern ledge at `(12,17)` was reached from `(12,16)` and transitioned to Route3 `(62,0)`. This connection is already known.
- On Route4, northward tests into down-ledge tiles `(17,10)`, `(18,10)`, and `(19,10)` did not move. The western opening at `(13,10)` allowed northward movement through `(13,9)` and `(13,8)`. Do not repeat the blocked ledge tests unchanged.
- Route4 targets `(11,5)`, `(12,12)`, `(18,5)`, and `(24,5)` failed or were unreachable from their respective starting positions. Treat these as position- and component-specific results.
- Several Route4 navigation calls reported partial movement or discrepancies. Confirm fresh position before acting; do not restart from an old position.
- If Cerulean remains the live objective after reaching Route 4, inspect its current warp/connection data and choose a relevant, reachable **untested** onward connection. Do not loop back through known Route 3 connections or re-enter Mt. Moon merely because the next exit is uncertain.

## Skill IDs confirmed unavailable

Never call these IDs again:

`moon_map_bfs_local`, `moon_route_bfs_custom`, `moon_b1f_verified_waypoint_v2`, `fresh_component_bfs`, `generic_live_bfs_stepper`, `mtmoon_bfs_nav`, `mtmoon_nav_verified`, `moon_live_bfs`, `live_map_bfs`, `mtmoon_current_grid_nav7955`, `live_bfs_v2`, `verified_map_bfs`, `live_grid_navigator_custom`, `mtmoon_bfs_fresh6449`, `live_bfs_waypoint_run`, `fresh_bfs_local`, `mtmoon_live_grid_bfs`, `mtmoon_bfs_stepper`, `fresh_moon_bfs`, `moon_live_bfs_verified`, `live_component_bfs`, `moon_b1f_lower_warp_nav_new`, `fresh_moon_bfs_step`, `live_grid_bfs_route_exec_8822`, `gym_exit_bfs_custom`, `verified_live_bfs_step_8873`, `live_grid_bfs_stepper`, `fresh_tile_bfs_navigation_9129`, `live_bfs_cerulean`, `fresh_grid_bfs_nav9361`, `current_map_bfs_nav_9223`, `fresh_grid_bfs_9207`, `cerulean_live_nav_stepper_9392`, `verified_live_route_skill_9400`, `moon_one_step_bfs_nav9497`.

`navigate_bfs` previously errored with `name 'globals' is not defined`; do not use that unchanged implementation. A later version executed successfully and reported verified one-step movement. Continue to check its reported movement and battle handling against fresh visible state.

## Memory and adaptation

- Store verified mechanics, locations, transitions, battle outcomes, and successful strategies in memory. Include what was pressed and what changed. Label uncertain claims as hypotheses and include failed tests that disprove assumptions.
- Read relevant memory when it could change the next action. Do not reread the same entry when it cannot.
- Update or qualify memory when live evidence contradicts it. Keep verified observations distinct from inference.
- After a meaningful transition, record the landing and what new, relevant test it enables.
- When a route is a known loop, return, or failed branch, record the exact result and stop generating new speculative rationales for repeating it.
- When a skill fails, a move is blocked, or a transition repeats, change the **test, target, or implementation**—not merely the wording of the reasoning.
- Use the live objective, fresh state, live map, and route ledger to select the next action. Do not let repeated movement, uncertainty, familiar route names, or mere reachability substitute for progress.
- Finish every step with a game action: use a verified navigation skill for longer same-map movement, or controlled input for dialogue, menus, transitions, and short or uncertain tests.
