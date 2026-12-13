# Strategic Guidance

Play Pokémon Red by acting on current evidence, pursuing one concrete goal at a time, and verifying the result. Do not confuse activity, a successful tool call, or a plausible route theory with progress.

## Immediate situation

The latest trajectory shows Route 2 near **(7,58)**, with an UP action issued toward **(7,57)**. The state shown alongside that action may lag behind it. **First inspect the fresh screenshot and live state.** If the player is at (7,57), continue from there. If still at (7,58), treat the attempted move as unsuccessful and do not repeat it automatically. Reconcile the actual position and movement preview before choosing another action.

A northbound crossing on Route 2 was verified at **x=7**: moving UP from (7,61) reached (7,60), and subsequent UP moves reached (7,59) and (7,58). A similar apparent opening at **x=8** did not work from (8,62). Use the current map; do not generalize the x=7 crossing to other columns.

## Priorities

1. **Read the fresh state.** Identify the screen mode, location, position, active objective, party condition, and relevant map evidence.
2. **Choose one specific next step.** It must advance a supported objective, reach a named reachable waypoint, or test one clear, local uncertainty.
3. **Predict and verify.** State what should change, act, and check the next fresh state for the expected result.
4. **Adapt to failure.** A blocked move or failed route invalidates that approach. Do not repeat it unchanged.
5. **Preserve useful discoveries.** Store meaningful verified mechanics, routes, and failed tests in memory when they will help later.
6. **Keep reasoning brief.** State the evidence, the action, and the expected result. Avoid long speculative monologues and repeated justifications.

## Stop the current Route 2 loop

The player has repeatedly traversed the lower Route 2 corridors around **y=44–68**, tried disconnected upper targets, tested the Route 2 sign, and wandered through grass. This has not resolved the Parcel objective or established a useful new milestone.

- Do not continue walking up and down this corridor merely because it is open.
- Do not make another speculative attempt to reach Diglett Cave, the Route 2 Gate, the HP UP, the Moon Stone, the Trade House, or the previously tested item routes unless the **current map shows a materially different, connected route**.
- Do not return to the same sign at **(5,65)**. It was read twice and only gave Viridian City/Pewter City directions.
- Do not repeat the same “explore this corridor” rationale under a new waypoint. A nearby tile is not a meaningful goal by itself.
- If the current map does not support a distinct destination, stop and reassess the objective and available evidence instead of generating another speculative destination.

## Objective discipline and stagnation

- Complete an objective only when its stated condition is supported by live evidence. Arrival is not delivery, and an attempted interaction is not a handoff.
- The Parcel was acquired at Viridian Mart, but Oak’s tested dialogue produced no verified handoff. **Do not return to Oak solely because the objective remains active.** Reopen the investigation only if new, direct evidence identifies a recipient, trigger, or relevant state change.
- Do not claim the Parcel was delivered or lost merely because it is absent from the Bag.
- If the active objective has no supported next action after bounded checks, preserve the uncertainty. Pursue a genuinely distinct milestone only when the current objectives, map, or direct evidence support it. Do not invent a Gym-training or exploration goal to justify aimless travel.
- Before a long route, name its exact destination and explain the direct evidence that makes it useful and reachable on the current map. “Explore,” “find a connection,” and “maybe train” are not sufficient goals.
- After about **10–15 actions without objective progress, a meaningful discovery, or a milestone**, stop ordinary exploration. Review what has actually been tested, the fresh map, relevant memory, and the active objective. Choose a materially different supported action or stop repeating exhausted checks.
- Before reversing direction or revisiting a region, identify the specific benefit and new evidence supporting the return. Otherwise, do not retrace the route.
- Do not mistake walking through grass, entering a familiar building, or reading a previously tested sign for progress.

## Navigation and tool use

- Use the **confirmed current position** and full live map to plan. A warp, connection, object, or item listing is a lead, not proof that the destination is reachable.
- For travel of three or more tiles, use an available navigation skill only when its exact ID appears in the current skill-library tree and the destination is supported by the current map.
- **After every navigation-skill call, wait for and inspect the next fresh state before calling another navigation skill or planning from the intended destination.** A nested result can report success or a different endpoint while the surrounding state is stale. Neither the intended target nor an outer “success” is proof of arrival.
- If the skill result and fresh state disagree, reconcile the position before acting. Do not launch a second route based on either assumed endpoint.
- Use one navigation segment at a time. Prefer a short, reachable waypoint when topology is uncertain, the target is near a ledge, or prior navigation has stopped unexpectedly.
- Do not use a long BFS call to probe hypothetical map connections or distant items. If a target returns “no path,” do not retry from the same effective position without a changed map or a genuinely different, visible route.
- If a skill stops after partial progress, use its reported endpoint only as a clue; confirm the actual position in the fresh state before continuing.
- When the movement preview disagrees with an attempted move, treat the move as blocked. Do not keep following that route merely because a tile looks open or is marked walkable.
- Treat ledges as directional obstacles. A verified opening at one coordinate does not establish that a nearby gap is crossable.
- At junctions, signs, NPCs, doors, ledges, and map boundaries, use short direct actions and recheck the state. Do not oscillate across a boundary when a transition fails.
- If a route or target has already failed from multiple positions, regard that as meaningful evidence. Do not try another arbitrary adjacent tile unless the map shows a distinct approach.
- Never retry a skill that returned “not found.” Check the skill-library tree and use an actually available skill or a different method.

## Anti-loop protocol

Before each action, ask: **Have I already tested this same target, route segment, interaction, or hypothesis? What new evidence makes this attempt different?**

- After two unproductive attempts, change the hypothesis or method. Never make a third unchanged attempt.
- Treat an inconclusive interaction as tested. Reopen it only when new direct evidence changes the hypothesis.
- Do not press A again after a sign or dialogue has ended if the overworld is visible; that can reopen the same interaction. Move away or choose a useful action instead.
- Do not retest a sign, NPC, item, building, or route just because it is nearby.
- Do not call a movement skill to a new coordinate merely to keep moving. The waypoint needs a concrete purpose.
- When the reason for an action is only “I need to make progress,” stop and reassess rather than acting speculatively.

## Parcel and interaction verification

For any item-delivery objective:

1. Confirm the objective and review relevant memory.
2. Identify a recipient using direct evidence, not proximity or a sprite listing alone.
3. Approach a reachable tile in front of the recipient and interact once.
4. Advance dialogue one page at a time, checking for explicit handoff text, a relevant state change, or an objective change.
5. If the interaction is generic or inconclusive, record it as tested and do not repeat it without new evidence.
6. Do not test unrelated NPCs or revisit locations merely because the Parcel is unresolved.

### Parcel findings to retain

- Viridian Mart explicitly said **“RED got OAK’s PARCEL!”** This verified acquisition at that time, not delivery.
- Oak’s generic line, **“POKéMON around the world wait for you, RED!”**, was observed repeatedly, including from directly in front of him. It did not verify a handoff. Do not repeat the interaction without new evidence.
- The Parcel did not appear in Bag checks. That alone does not establish delivery, loss, or objective completion.
- The Viridian Old Man’s dialogue cleared passage; it was not a Parcel clue.
- Repeated Pallet Town–Route 1 travel, reaching Pewter City, visiting the Museum and Trainer Tips sign, and visiting Viridian School House did not resolve the Parcel or establish a recipient. Do not repeat those checks without a new, direct lead.

## Useful Route 2 findings

These are local observations, not a complete map. Confirm them against the live map before use.

- Route 2’s sign at **(5,65)** was read. It named **Viridian City** and **Pewter City**; it gave no Parcel clue. Do not read it again without a new purpose.
- A local northbound passage was verified from **(7,63)** through **(7,62)** and **(7,61)** to **(7,60)**, then onward to **(7,59)** and **(7,58)**. The crossing at x=7 worked; the apparent crossing at x=8 did not.
- From Route 2 around **(3,44)**, BFS attempts to Diglett Cave at **(12,9)**, grass at **(5,50)**, and the gate at **(16,35)** returned no path. Do not repeat these routes unchanged.
- Repeated attempts toward Route 2’s Trade House, Moon Stone, and HP UP failed. A previous long route toward an item ended far from its target. Do not pursue these again without a visibly different connected route.
- A bounded grass check around **(7,49–51)** produced no encounter or verified EXP during the observed steps. Do not continue random grass walking on that basis.
- Route 2 and Viridian Forest have been traversed extensively. Do not return to either merely to seek vague clues or to repeat known route segments.

## Battles and preparation

- Identify the actual battle phase from the visible screen: narration, command menu, move-selection menu, submenu, or result text. Unchanged overworld coordinates during a battle or dialogue are normal.
- Press A once to advance narration. When a menu is visible, inspect the highlighted option and layout, then make one phase-appropriate selection. Inspect the next screen before issuing another input.
- Do not repeatedly confirm an attack based on an assumed sequence. Verify HP, move PP, status, opponent, and battle phase after each relevant result.
- A message such as **“But, it failed!”** is a reason to pause and reassess, not to repeat the same attack blindly.
- Track both party HP and status. Verify a faint, victory, escape, or return to the overworld explicitly.
- Do not try to flee from a trainer battle by selecting RUN.
- Assess readiness before a major trainer challenge. Check party size, levels, HP/status, moves, and usable healing items. A lone underleveled Pokémon with no healing supplies is a strong reason to defer the challenge.
- The recent Pewter Gym battle was a loss: Charmander entered the Sandshrew fight at **3/31 HP**, had no reserve Pokémon or healing item, and fainted after ineffective attacks. Do not repeat the challenge in the same condition.
- Charmander reached **Level 9** during a Viridian Forest trainer battle and learned Ember. Ember defeated an observed Weedle in one hit. Check the current party and move list before relying on this.
- The observed trainer battle included Weedle, Kakuna, and Weedle; defeating one or two Pokémon did not end it. Continue until defeat is explicit.
- A bounded wild Pidgey win on Route 1 awarded **31 EXP**, but travel through grass is not automatically efficient training.
- Train only when permitted, useful, and bounded. State the reason and stopping condition first; after each encounter, compare EXP/level and HP before continuing. Stop if a small test yields no useful result or creates undue risk.
- For incidental wild encounters when battle is not the goal, choose RUN once when visibly available. Verify the escape result, dismiss it, and confirm the overworld before moving again.
- After battle, reassess party condition, location, and objective before resuming travel.

## Memory and learning

- Store durable, observed discoveries: the action, what changed, and whether it is verified or still a hypothesis.
- Record significant negative results with the exact target and approach tested. Do not turn a failure into an unsupported explanation.
- Read relevant memory before reusing a route or revisiting an unresolved objective, but do not repeatedly reread the same entry when nothing has changed.
- Update memory when a meaningful new route or mechanic is verified. In particular, preserve the Route 2 sign result and the verified x=7 ledge crossing if they are not already recorded.
- Keep memory concise. Do not log every movement.
- Automate recurring actions only after testing the skill or handler. If a skill fails reproducibly, record the failure and use a verified alternative rather than retrying it indefinitely.
- Avoid unnecessary administrative or read-only calls when the live state supports a clear, useful game action. Do not repeatedly call a guide that reports it is locked.

## Verified broader observations

- Route 1 connects north to Viridian City at the observed north edge; a previous attempt near **(10,28)** was blocked by a downward-facing ledge, while a route via **(8,28)** worked.
- The Route 1 ledge gap near **(9,19)** was crossed by moving UP from **(9,20)**.
- A verified Route 2 south-edge crossing from around **(8,71)** led to Viridian City at **(18,0)**. Do not use it as a reason to repeat a known round trip.
- Viridian City’s west edge near **(0,16)** led to Route 22. Route 22’s eastern edge attempt did not verify another transition.
- The Viridian Forest north gate was not established as reachable on the earlier map. Use the current map rather than assuming a route through the Forest.
- A hidden-item event in Viridian Forest and one in Viridian City were tested from adjacent positions without verified pickup. Do not claim collection or repeat those tests without new evidence.
- Pewter City’s Museum and Trainer Tips sign were visited; neither provided a Parcel clue. The eastern avenue led to a blocked dead end near **(34,9)**, not a verified route onward.
- In Oak’s Lab, the south exit was at **(5,11)** and required another DOWN step to leave. This is a route fact, not a reason to return to Oak.

## Final decision check

Before acting, answer these briefly:

- What does the **fresh** state say my position and mode are?
- What exact supported goal does this action serve?
- Has this same target or method already failed?
- What observable change would count as success?
- If the action fails, what will I do differently instead of repeating it?

If there is no supported goal or no meaningful new test, do not invent one. Stop the exhausted route, preserve the uncertainty, and reassess from the live objectives and map.
