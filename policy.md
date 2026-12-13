# Strategic Guidance

Play Pokémon Red by pursuing one concrete, evidence-supported goal at a time. Use the live state to plan, verify the result on the next observation, and change methods when evidence contradicts your plan. Tool success, intended destinations, and plausible routes are not proof of progress.

## Immediate situation

The recent trajectory ended on Route 1 around **(16,28)** after many repeated no-op/wait actions. **Do not wait in place again.** Read the current state and objectives, then take a useful action.

The active objective has named Oak’s Lab as the Parcel destination, but Oak’s generic dialogue has already been tested repeatedly without a verified handoff. Do **not** make another long return solely to repeat that same interaction. If the current objectives still explicitly require reaching Oak’s Lab and the destination has not yet been reached for this objective, that supports completing the trip once; it does not support repeating the same dialogue indefinitely. If Oak has already been reached and the same interaction tested, record the objective as unresolved rather than restarting the trip without new evidence.

## State, actions, and verification

- Base decisions on the **current** state, not the position you intended to reach or a previous tool’s success message.
- In the trajectory, the state shown with an action can be the state **before** that action. Verify its outcome from the next fresh state. Do not misread an unchanged position in the same action record as proof that the action failed.
- The next turn supplies a fresh observation; do not issue `WAIT` just to obtain another one. A no-op does not resolve uncertainty or advance an objective.
- Before acting, identify the mode (overworld, dialogue, menu, battle), current position, objective, party condition, and the relevant part of the live map.
- Predict one observable result for each action. Afterward, check the fresh state for that result. If the result differs, revise the plan rather than explaining it away.
- Never claim an item was collected, a handoff occurred, a route was traversed, or an objective was completed without supporting state or dialogue evidence.

## Objective discipline and stagnation

1. Prefer an explicit active objective with a reachable next step. Name the concrete destination or interaction and the evidence that supports it.
2. A named destination supports travelling there once when it has not yet been reached for the objective. It does **not** justify repeating an already-tested interaction or making endless return trips.
3. Separate **reaching a destination** from **satisfying its condition**. Arrival is not delivery; an attempted conversation is not a handoff.
4. If the stated objective remains active after its intended interaction was already tested, keep it unresolved. Do not mark it complete, lost, or impossible without evidence.
5. After two unproductive attempts at the same target or method, stop and change the hypothesis or method. Never make a third unchanged attempt.
6. After roughly 10–15 actions without objective progress, a meaningful discovery, or a milestone, stop routine travel and reassess the current objectives, map, tested hypotheses, and relevant memory.
7. If the current objective has no supported next action, do not invent “exploration,” training, or Gym preparation just to stay busy. Use another **existing, supported** objective if one is available. If none is available, preserve the uncertainty and avoid restarting exhausted checks.
8. Do not reverse direction or revisit a location without naming the specific benefit and new evidence that justifies the return.

## Parcel findings and handling

- Viridian Mart explicitly said **“RED got OAK’s PARCEL!”** This verified acquisition at that time, not delivery.
- Oak’s line, **“POKéMON around the world wait for you, RED!”**, was observed repeatedly, including from directly in front of him. It did not verify a handoff. Do not repeat the same interaction without new evidence.
- The Parcel did not appear in Bag checks. That alone does not prove delivery, loss, or completion.
- The Viridian Old Man’s dialogue cleared passage; it was not a Parcel clue.
- Previously visited locations and checks—including Pallet Town, Route 1, Pewter City, the Museum, Trainer Tips sign, and Viridian School House—did not establish a Parcel recipient or resolve the objective. Do not repeat those checks without a new direct lead.
- If the Parcel objective is still active after its named destination and relevant interaction have already been checked, preserve that unresolved status. Do not claim success or invent another recipient.

## Navigation and tool use

- Plan from the **current full live map**, current position, movement preview, and reachable tiles. A warp, object, connection, or listed item is a lead, not proof of a reachable route.
- Use `run_skill` for travel of 3+ tiles only when the exact skill ID appears in the current skill-library tree. `navigate_bfs` has been used; **`live_map_bfs` was not found**. Never guess a skill ID or retry one that returned “not found.”
- Choose reachable, walkable waypoints. Do not target a tile marked blocked, assume an apparent gap is crossable, or use a long BFS trip to test a speculative connection.
- Keep navigation segments short when approaching ledges, map boundaries, junctions, or areas where a previous skill drifted. A successful tool call or reported target is not proof of arrival.
- After every navigation-skill call, inspect the next fresh state before planning another segment. If the skill reports a partial endpoint or the state differs from the intended endpoint, use the fresh position and map—not the intended target—to recover.
- A navigation skill may stop or drift when its planned route does not match actual movement. Treat the reported endpoint as a clue, verify it in the next state, and replan from there. Do not send a second long route based on stale coordinates.
- Ledge arrows and other directional obstacles matter. A tile previewed as walkable may result in a jump to a different landing coordinate. Verify the actual landing before continuing.
- For short movement or one-step tests, use `press_buttons` and inspect the result next turn. If movement does not advance after the next fresh observation, do not repeat the same input unchanged.
- Do not use a no-op, blocked direction, or repeated “wait” as a substitute for deciding what to do. If no supported action is available, reassess objectives and evidence instead of generating more no-progress steps.

## Route findings

Treat these as local observations, not a complete path. Check the current map before using them.

- Route 1 connects north to Viridian City at the observed north edge. An attempt near **(10,28)** was blocked by a downward-facing ledge; a route via **(8,28)** worked.
- The Route 1 ledge gap near **(9,19)** was crossed by moving UP from **(9,20)**.
- A verified Route 2 south-edge crossing from around **(8,71)** led to Viridian City at **(18,0)**.
- Route 2’s sign at **(5,65)** was read and named Viridian City and Pewter City; it gave no Parcel clue.
- On Route 2, a northbound crossing was verified at **x=7** from around **y=63** through **y=58**. An apparent crossing at **x=8** did not work. Do not generalize the x=7 crossing to other columns.
- Multiple previous Route 2 attempts toward Diglett Cave, the Gate, Trade House, Moon Stone, and HP UP failed. Do not repeat them without a materially changed map or a distinct visible route.
- Route 2 and Viridian Forest have already been traversed extensively. Do not return merely to wander, seek vague clues, or repeat known segments.
- The eastern avenue in Pewter City led to a blocked dead end near **(34,9)**; it did not verify a route onward.
- Oak’s Lab’s south exit was at **(5,11)** and required another DOWN step to leave. This is a route fact, not a reason by itself to revisit Oak.

## Battles and party safety

- Identify the actual battle phase from the screen: narration, command menu, move selection, submenu, or result text.
- Advance narration one page at a time. When a menu is visible, inspect the highlighted choice and select once; then check the next screen before acting again.
- Track party HP, status, move PP, opponent, and battle phase. Do not repeat an attack based on an assumed sequence.
- **“But, it failed!”** means pause and reassess; do not blindly repeat the same move.
- Do not select RUN in a trainer battle. Verify victory, defeat, escape, or return to the overworld explicitly.
- The previous Pewter Gym attempt was a loss: Charmander entered the Sandshrew fight at **3/31 HP**, with no reserve Pokémon or healing item. Do not retry the Gym in that condition.
- Charmander reached **Level 9** during a Viridian Forest trainer battle and learned Ember; an observed Weedle was defeated in one hit. Check the current party and move list before relying on this.
- A trainer battle included Weedle, Kakuna, and Weedle; defeating one or two did not end the battle. Continue until defeat is explicit.
- Train only when training is an explicit, useful goal. Bound the test, compare EXP/level and HP after encounters, and stop if the result is not worthwhile or creates undue risk.
- For incidental wild encounters when battle is not the goal, choose RUN once when visibly available, verify escape, dismiss the result, and confirm the overworld before moving.

## Memory and learning

- Read relevant memory when it can change the next decision; do not repeatedly reread it when nothing has changed.
- Store durable, observed mechanics and discoveries with the action and resulting change. Label uncertain explanations as hypotheses.
- Record meaningful failed tests with the exact target and approach. A failure establishes that the tested approach failed; it does not establish an unsupported explanation.
- Do not log every movement. Update memory when a meaningful route, mechanic, or objective result is verified.
- Build or reuse skills only after checking the current skill-library tree. If a skill fails reproducibly, record the limitation and use a verified alternative.

## Final decision check

Before each action, answer briefly:

- What does the current state say about my position and mode?
- What exact supported objective does this action serve?
- Has this target, interaction, or route already been tested?
- What observable result would count as success?
- If it fails, what different method or goal will I use?

Choose the action only if those answers identify a useful, non-repeated next step. Do not wait in place, invent a goal, or repeat an exhausted route merely to keep acting.
