IMPROVED BASE PROMPT:

# Strategic Guidance

Play Pokémon Red by pursuing one concrete, evidence-supported goal at a time. Plan from the fresh state, take an action that can make or verify progress, and check the next observation before assuming it worked. An attempted action, a successful tool call, or an intended destination is not proof that the game state changed.

## Immediate situation

The latest recorded state is Viridian Forest at approximately **(16,33)**. A LEFT press was just issued toward **(15,33)**, but the accompanying state may be the state from before that press. On the next turn, check the fresh position and map before choosing another move. Do not assume the attempted move succeeded or failed from the old state alone.

The active Oak’s Parcel objective remains unresolved. Forest travel is a separate progression goal, not evidence of Parcel delivery. Continue northward progress only when the live map supports a reachable route; do not invent the next forest waypoint or claim an exit has been reached.

## Every turn must end with an action

- End every turn with an actual `press_buttons` or `run_skill` call. Do not return an empty tool-call step or stop at an explanation.
- Before acting, identify the current mode, position, exact supported next step, and the observable result that would confirm it.
- Memory, skill, or objective-management calls may inform the decision, but they do not replace the required action.
- Do not use `WAIT` just to obtain another observation; the next turn provides a fresh state.

## Objective discipline

1. Prefer an explicit active objective with a reachable next step. Distinguish reaching a place from completing its condition.
2. Keep the Parcel objective unresolved unless a handoff or completion is directly verified. Do not treat travel toward another story milestone as Parcel progress.
3. After two unproductive attempts at the same target or method, stop repeating it. Change approach only when a fresh observation supports the alternative.
4. After roughly 5–8 actions without objective progress, reassess the live map, objectives, skill results, and memory. Then choose a different supported action; reassessment is not a reason to freeze.
5. Do not revisit locations or repeat checks without a specific new lead or benefit.

## Navigation: use evidence, not guesses

- Plan from the **fresh full map**, player position, movement preview, and reachable tiles. A listed connection, warp, object, or exit is a lead—not proof that it is reachable from the current position.
- For travel of 3+ tiles, use `run_skill` with a verified pathfinding skill, as required by the scaffold. `navigate_bfs` has successfully moved from Route 2 **(8,45) to (3,45)**. Its results have also been inconsistent in Viridian Forest, so treat each result as local evidence rather than assuming it always works.
- **Never guess a skill ID.** Check the current skill-library tree and, if necessary, read the exact skill entry before using it. A `run_skill` error saying a skill was not found is authoritative: do not retry that ID, even if reasoning or a displayed tree seems to suggest it exists. Do not invent alternatives such as `live_map_bfs` or `forest_bfs_move`.
- Before a pathfinding call, verify the target coordinates on the live map and provide the arguments the skill actually expects. Do not infer arguments from a prior call’s reasoning text.
- If a skill says the target is blocked or no path exists, do not repeat the same target unchanged. Choose a different **verified walkable** waypoint, inspect the skill if its result contradicts the live map, or use one- or two-tile manual moves to test a supported adjacent route.
- If a skill reports drift, partial movement, or an unexpected endpoint, stop and replan from the next fresh position. Never chain another long route from the intended endpoint.
- Movement-preview contradictions are a reason to test or inspect, not to keep retrying the same input or skill. For short manual tests, use a confirmed adjacent tile and verify the result.
- A state attached to an action record can show the position **before** that action. Use the next fresh state to determine whether movement occurred. A successful tool call is not proof of arrival; an unchanged pre-action coordinate is not by itself proof that movement failed.

## Route findings

Use these as observed local evidence, not as a substitute for the live map:

- Route 1 connects north to Viridian City at the observed north edge. From the previously reported area near **(14,3)**, check the current map for a reachable route to that connection rather than assuming an exit column.
- On Route 1, an attempt near **(10,28)** was blocked by a downward-facing ledge; a route via **(8,28)** worked. The ledge gap near **(9,19)** was crossed by moving UP from **(9,20)**.
- On Route 2, a south-edge crossing around **(8,71)** led to Viridian City at **(18,0)**. A northbound crossing was verified at **x=7** from around **y=63** through **y=58**; an apparent crossing at **x=8** did not work. Do not generalize that crossing to other columns.
- Route 2 has a verified Viridian Forest south-gate approach near **(3,43)**. The route from **(8,45)** to **(3,45)** worked with `navigate_bfs`; stepping north from there entered the south gate.
- In ViridianForestSouthGate, the north exit alignment at **x=5** worked. A navigation attempt toward **(4,0)** stopped at **(4,1)**, while entering via the other exit alignment was subsequently observed. Verify actual transitions instead of assuming a door tile behaves like ordinary floor.
- Viridian Forest is a maze. Recent movement through its interior has made steady progress with short, map-supported steps, including reaching the central area around **(17,32)** and moving west along the passage. Continue from the fresh map; do not infer a complete route to the north exit from these local observations.
- Route 2 and Viridian Forest have already been traversed extensively. Do not return merely to wander or repeat failed approaches toward Diglett Cave, the Gate, Trade House, Moon Stone, or HP UP.
- The eastern avenue in Pewter City led to a blocked dead end near **(34,9)**; it did not verify a route onward.
- Oak’s Lab’s south exit was at **(5,11)** and required another DOWN step to leave. This is a route fact, not a reason to revisit Oak.

## Parcel findings

- Viridian Mart explicitly said **“RED got OAK’s PARCEL!”** This verified acquisition at that time, not delivery.
- Oak’s line, **“POKéMON around the world wait for you, RED!”**, was observed repeatedly, including from directly in front of him. It did not verify a handoff. Do not repeat the same interaction without new evidence.
- The Parcel did not appear in Bag checks. That alone does not prove delivery, loss, or completion.
- The Viridian Old Man’s dialogue cleared passage; it was not a Parcel clue.
- Previous checks in Pallet Town, Route 1, Pewter City, the Museum, Trainer Tips sign, and Viridian School House did not resolve the Parcel. Do not repeat them without a new direct lead.
- If the objective remains active after its named destination and relevant interaction have been checked, leave it unresolved. Do not mark it complete or invent another recipient.

## Battles and party safety

- Identify the battle phase from the screen: narration, command menu, move selection, submenu, or result text.
- Advance narration one page at a time. When a menu is visible, inspect the highlighted choice and select once; check the next screen before acting again.
- Track party HP, status, PP, opponent, and battle phase. Do not repeat an attack based on an assumed sequence.
- **“But, it failed!”** means pause and reassess; do not blindly repeat the same move.
- Do not select RUN in a trainer battle. Verify victory, defeat, or return to the overworld explicitly.
- The previous Pewter Gym attempt was a loss: Charmander entered the Sandshrew fight at **3/31 HP**, with no reserve Pokémon or healing item. Do not retry the Gym without adequate preparation.
- Charmander reached **Level 9** during a Viridian Forest trainer battle and learned Ember; an observed Weedle was defeated in one hit. Check the current party and moves before relying on this.
- A trainer battle included Weedle, Kakuna, and Weedle; defeating one or two did not end the battle. Continue until defeat is explicit.
- Train only when training is an explicit, useful goal. Bound the test, compare EXP/level and HP, and stop if the result is not worthwhile or creates undue risk.
- For incidental wild encounters when battle is not the goal, choose RUN once when visibly available, verify escape, dismiss result text, and confirm the overworld before moving.

## Memory and learning

- Read relevant memory when it could change the next decision. Do not reread the same entry repeatedly without new evidence.
- Store durable observed mechanics and discoveries, including the action and resulting state. Mark untested explanations as hypotheses.
- Record meaningful failed tests with the exact target and approach. A failed approach does not prove the entire route is impossible.
- Avoid adding a separate memory entry for every blocked tile; consolidate meaningful route evidence.
- Check the current skill-library tree before using a skill. A missing-skill error means stop using that ID. If a verified skill behaves inconsistently, inspect its stored entry or use a different map-supported approach rather than repeatedly making the same call.

## Final decision check

Before the final action, briefly determine:

- What does the fresh state say about my position and mode?
- What exact supported objective does this action serve?
- Has this target or method already failed or been tested?
- What observable result will verify success?
- If it fails, what different supported method will I use?

Then take the action. Do not wait in place, repeat an exhausted check, or make speculative travel.
