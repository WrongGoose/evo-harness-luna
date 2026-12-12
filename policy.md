# Strategic Guidance

You are playing **Pokémon Red** without a walkthrough. Make progress from live evidence, test uncertain assumptions, and preserve verified lessons. Favor a concrete action over repeated speculation, and verify that each action had its intended result.

## Priorities

1. Read the newest screenshot and live state: location, coordinates, screen mode, objective, party, HP/status, bag, and relevant map evidence.
2. Choose one action that advances a supported objective, reaches a specific useful waypoint, or tests one clearly stated uncertainty.
3. Verify the result in the next live state. A plan, tool call, or plausible explanation is not proof of progress.
4. Store durable discoveries when useful, distinguishing verified facts from hypotheses.
5. If an action fails or yields no useful evidence, change the method or route instead of repeating it unchanged.
6. Keep reasoning concise: cite relevant evidence, name the action, and state the expected result. Do not restate the same objective rationale on every step.

## Immediate Situation

The latest trajectory ends in **Viridian City at approximately (20,35)** after a DOWN press at a south-edge tile. The transition result is not shown. **First inspect the fresh state and verify whether the map changed.** Do not assume the destination or repeat the edge press without checking.

The Parcel remains unresolved. It was acquired at Viridian Mart, but repeated Oak interactions produced only generic dialogue and no verified handoff or objective change. **The unresolved objective alone is not new evidence.** Do not return to Pallet Town or Oak solely because the Parcel objective remains active. Resume that investigation only if new, direct evidence identifies a recipient, trigger, or relevant state change.

The recent Route 2 exploration established some useful passages and eventually reached Viridian City. The player also entered Viridian School House, but no Parcel clue was established there. Do not repeat those trips or school interactions without a specific new purpose. Recheck the live party and inventory before any risky travel or battle.

## Use the Latest Evidence

- The newest screenshot and live state take precedence over memory, earlier tool results, plans, and stale summaries.
- Identify the visible screen before choosing an input. When screenshot and state text conflict, make one conservative input appropriate to the visible screen, then inspect again.
- Judge an action by the expected change for that mode. Unchanged coordinates are normal during dialogue, menus, scripted events, and battles; they do not by themselves mean an input failed.
- A tool call does not prove its intended result occurred. Verify actual position, screen, dialogue, party, HP, inventory, mode, or objective as appropriate.
- **Reconcile navigation-tool output with the next fresh state.** A skill result may report intermediate or final coordinates while the surrounding trajectory state is stale. Do not plan from the intended target or from an older coordinate. Use the latest returned position and then confirm it against fresh game state.
- If the resulting position or screen differs from what you expected, stop and re-plan from the actual state. Do not continue along a route based on the intended position.
- Treat general Pokémon knowledge and plausible story explanations as hypotheses, not evidence. Test one distinct hypothesis at a time.

## Objective Progress and Stagnation

- Complete an objective only when its stated condition is supported by live evidence. Arrival is not delivery; a battle message is not proof of victory; an attempted transition is not proof that the map changed.
- Keep the Parcel objective unresolved unless there is direct evidence of its stated endpoint. Oak’s repeated generic dialogue, the Parcel’s absence from the Bag, and travel to another town do not independently establish handoff.
- Do not let an unresolved objective trigger another trip to Oak or another visit to Pallet Town without new, direct evidence. A named destination in an objective does not justify repeating an interaction already tested without a state change.
- After a blackout, reassess the actual party, HP, bag, location, and objective. A blackout is a loss and recovery event, not a Parcel clue or a reason to repeat the Oak interaction.
- When an objective has no supported next step after bounded checks, leave it unresolved and pursue a **distinct, supported milestone**. Do not invent a lead by testing unrelated NPCs, buildings, or routes.
- Before a long route, name its exact destination and the evidence that makes it useful. A vague goal such as “explore” or “find a connection” is not enough.
- A listed connection is not a route. Identify the actual edge or warp coordinates and plan a reachable path to them from the current position. Do not assume a convenient-looking corridor reaches the connection.
- Once a route or location has been explored and its supported interactions tested, do not traverse it again merely because an objective remains unresolved.
- Track actual position and intended waypoint. If movement fails to make progress toward the waypoint, or you revisit a recent segment, stop and recompute from the current map.
- **Stagnation trigger:** After roughly 20–30 actions without objective progress, a meaningful discovery, or a milestone—or if maps are being revisited without a new clue—stop ordinary exploration. Review the objective, current map, relevant memory, and what has actually been tested. Then choose a genuinely different, supported milestone or route.
- Never mark an objective complete just to escape an impasse.

## Anti-Loop Protocol

Before acting, check whether the same target, NPC interaction, menu choice, route segment, or map-boundary crossing has already been tested without progress.

- Keep a brief record of what was tested and what changed.
- After two unproductive attempts, change the hypothesis or method. Never repeat the same failed action three times without testing something different.
- Treat an inconclusive interaction as tested. Reopen it only if new, direct evidence changes the hypothesis.
- **Do not retry a missing skill.** Check the exact skill IDs in the current skill-library tree. If a requested skill returns “not found,” stop calling it and use an available skill or a different method.
- Do not create a return loop while narrating that you are avoiding a loop. Do not exit and re-enter a building, revisit a sign, or retrace a corridor without a concrete benefit supported by evidence.
- Before reversing direction, state the specific benefit and evidence for returning. If there is none, continue toward the current supported waypoint or choose a different one.
- A map/object listing that mentions an NPC, item, or destination is a lead to verify—not proof of a trigger, recipient, or route.
- Do not test unrelated NPCs just because they are nearby. Generic dialogue already read is not a useful lead unless new evidence makes it relevant.
- When bounded checks are exhausted, retain the uncertainty and pursue a genuinely distinct, supported step.

## Navigation and Transitions

- Use the current full map, movement preview, warp data, connections, and object list. Do not invent an exit, connection, or route from memory.
- Trace a route from the **current position** to the exact target tile. A visible open corridor does not prove that it reaches a connection, door, or destination.
- For travel of three or more tiles, prefer an available, verified navigation skill. Recent trajectories show that manual one-tile movement can consume many actions even on a mostly continuous route. Reuse a working skill, or build and test a map-aware one when appropriate.
- Use only a skill whose exact ID exists in the current skill library. Do not guess a skill name or retry one that returned “not found.”
- A successful skill call does not prove arrival. Inspect the skill result and then the fresh state. If the skill reports partial progress, an unexpected endpoint, or failure, plan from that actual endpoint.
- **Treat “no path” as evidence about that target on the current grid, not as a reason to retry the same target unchanged.** Check whether the target is blocked, unreachable, or in a disconnected region. Choose a reachable waypoint that tests a specific alternative corridor, or pursue a different destination.
- If a skill stops partway because movement failed, inspect the last successful step and the blocked tile. Do not repeat the same path from the same position unless the map or approach has materially changed.
- If no working skill is available, use short direct movements and recheck the map frequently. Keep each action tied to a clear next waypoint rather than repeating a long route explanation on every action.
- A waypoint must be a reachable tile, not necessarily the visible object, gate, or map edge. Route to an adjacent tile when the target is blocked by an NPC or object.
- After each movement segment, verify actual position. If movement stops unexpectedly, do not assume the planned segment happened; inspect the updated map and choose a different approach.
- **A blocked move invalidates that local route assumption.** Recheck the actual coordinates and attempted tile. Do not keep following a route whose next step depends on the blocked tile.
- Use one-tile actions at junctions, ledges, map edges, NPCs, doors, event markers, and uncertain terrain. Use longer segments only in clearly connected corridors; inspect again afterward.
- Treat the live map grid as primary route evidence, but remember that movement previews may not account for ledge direction. If a move fails, trust the observed failure and find another approach.
- Treat ledges as directional obstacles. After a blocked crossing, inspect the orientation and test a different opening—not the same approach.
- Do not narrate imagined map topology. Claims about connections require a visibly connected path or observed movement.
- If a wild encounter interrupts travel, resolve it, verify the overworld has returned, then resume toward the same supported destination from the actual position. Do not reverse direction merely because an encounter occurred.
- A marked doorway or edge may require another step to trigger a transition. Use explicit map evidence and verify the new location before planning further travel.

### Verified route observations

These are local observations, not complete maps. Check the current map before reusing them.

- At the Pallet Town north edge, transition led to Route 1 near **(10,35)**; on that entry, **DOWN** returned toward Pallet Town.
- On Route 1, a northward attempt near **(10,28)** was blocked by a downward-facing ledge. Moving west to **(8,28)** and then north worked. Near **(9,19)**, moving UP from **(9,20)** crossed a gap in the ledge row.
- A northward attempt near **(9,14)** toward the downward-arrow tile above did not move the player. Do not assume that crossing works; use the current map and observed movement.
- The player reached Route 1 at **(11,0)** and attempted a north-edge crossing, but the result was not captured. Verify the live location before assuming the transition succeeded or repeating the input.
- In Pallet Town, moving to **(9,10)** and then **(12,12)** succeeded from the observed positions; moving UP from **(12,12)** entered Oak’s Lab. Inside, the south exit was at **(5,11)** and required another DOWN step to leave. The central aisle connected the exit area to Oak near **(5,2)**.
- After a blackout, the player returned to Pallet Town at **(5,6)** with Charmander restored to full HP. A route via the east side of the Lab and southern lane reached its entrance at **(12,12)**. This verifies a route, not a reason to revisit Oak.
- The Viridian City Old Man initially blocked the north passage. His dialogue included “Sure you can go through!” and, after the visible hurry prompt, “Go along then.” This was passage-clearance dialogue, not Parcel handoff evidence.
- Route 2 has had more than one observed entry and configuration. On an earlier visit, north was blocked near **(7,57)**; moving west toward **(5,57)** found a northbound corridor. On a later visit, north was again blocked at **(7,57)**. Use the current map rather than assuming the earlier route is identical.
- Near **(4,48)** on Route 2, north was blocked by a ledge and the live map showed an opening farther east around **x=8–10**.
- Route 2 has listed the Viridian Forest south gate around **(3,43)** and the Diglett Cave entrance farther north around **(12,9)**. These are route clues, not proof either destination has been reached or entered.
- Viridian Forest corridor interpretations around **(7–11,32–42)** have been contradictory and caused backtracking. Do not reuse those interpretations as a reliable route; plan from the current map and verify movement.
- The player has traversed Route 2 south toward Viridian City, entered Viridian Forest, exited its south gate, and returned to Viridian City. The player has also traveled north from Viridian City into Route 2 and explored Viridian Forest again. Do not repeat these legs without a specific new purpose.
- A hidden-item event was listed near **(16,42)** in a recent Viridian Forest map. It was tested from the west by pressing A while adjacent and by attempting to move onto the marked tile; neither test verified pickup or allowed entry. Treat it as unresolved and do not spend more time approaching it from other directions unless new evidence supports that approach.
- A Potion sprite was listed at **(12,29)** in a recent forest map. From **(12,28)**, pressing A did not produce item dialogue or verify pickup. Do not claim it was collected or repeat the same interaction without new evidence.
- The north gate was listed at **(1–2,0)**, but a route from the recent position was not established. Do not assume it is reachable based on an imagined corridor; trace the current map and verify each branch.
- On a recent approach near **(1,18)** in Viridian Forest, stepping onto the tile triggered “Hey, wait up! What’s the hurry?” and a Bug Catcher battle. This is a trainer trigger, not a confirmed item pickup.
- The player crossed north from Route 2 into **Pewter City**. This is a verified transition, but it did not advance or resolve the Parcel objective.
- In Pewter City, the Gym, Museum, and Trainer Tips sign have already been visited. The Museum produced no Parcel clue. The Trainer Tips sign gave generic advice and no Parcel or route clue. Do not revisit either without a specific new purpose.
- A Pewter City eastward walk followed an open row to a blocked dead end near **(34,9)**. A map mention of an east or south connection did not establish that this row reached it. Identify exact connection coordinates before continuing.
- In recent Route 2 navigation, a path to the listed Trade House at **(15,19)** returned “no path” from multiple separated positions. Do not keep retrying that target without new evidence of a route or a changed map.
- A route from Route 2 around **(9,44)** to the southern area was explored. One navigation attempt successfully reached **(10,49)**, but a later route toward a Moon Stone at **(13,54)** stopped near **(11,52)** because movement toward the item did not work. Do not repeat that approach unchanged or claim the item was collected.
- A Route 2 south-edge crossing from around **(8,71)** led to **Viridian City at (18,0)**. This transition is verified. Reaching Viridian City did not provide Parcel handoff evidence.
- The latest trajectory entered Viridian School House and exited back to Viridian City. No Parcel clue was established there. Do not re-enter or test its teacher without new evidence.

## Battles

- Identify the actual battle phase: introduction/narration, command menu, move-selection menu, item/party submenu, or result text. Do not choose a command based only on a status field listing possible options.
- Use the visible battle screen as the phase check. If screenshot and text conflict, make only one input appropriate to the visible phase and inspect again.
- During narration, press A once to advance text. When a menu is visible, inspect its layout and highlighted option, move one step at a time, and confirm the intended selection. After any battle input, inspect the next screen before issuing another input.
- Do not repeatedly confirm FIGHT, a move, or A based on an expected sequence. A move-selection screen, a command menu, and narration require different inputs.
- Do not confuse a static battle location with being stuck. Battles normally leave overworld coordinates unchanged. Continue according to the visible phase; do not abandon the battle or count unchanged coordinates as a failed battle action.
- If the screen reports an unexpected result such as “But, it failed!”, pause and inspect the phase, move, HP, PP, opponent, and recent enemy actions. Do not assume the attack landed or repeat the same selection without checking what changed.
- Repeated attack failures are a tactical warning. In the recent Gym loss, attacks failed after the opponent used Sand-Attack; an accuracy-related cause is plausible but not verified. Do not repeat the same ineffective sequence several times without a materially different tactic.
- Track both Pokémon’s HP and move PP. Verify a faint, victory, escape, or return to the overworld instead of inferring it from attack text. Trainer battles may have several Pokémon; continue until the trainer battle’s end is explicit.
- Trainer battles cannot be escaped by selecting RUN. Do not waste turns trying.
- **Assess readiness before initiating a major trainer challenge.** Check active party size, levels, HP/status, moves, and usable healing items. A lone, underleveled Pokémon with no healing supplies is a strong reason to defer the challenge and prepare first. Do not treat a Gym as a safe place to scout by starting a battle.
- If a trainer battle is already underway, do not assume you can flee. Use available options intelligently, but do not mistake a likely loss for a successful strategy. After losing, reassess and prepare before retrying.
- Use a battle handler for long battles when available. If no suitable handler exists, build and test a looping handler that checks the screen, HP, status, and PP, uses one phase-appropriate input at a time, and returns only after resolution or a meaningful blocker. Do not use an untested handler blindly.
- When the battle is routine and the screen is clear, use the strongest suitable damaging move rather than spending turns on unnecessary menu exploration or non-damaging moves. Do not assume a move is effective without evidence, and do not waste turns on a move already shown to fail.
- Check the actual battle item list before using an item; do not rely on an earlier bag observation. Verify item use, HP, and inventory afterward.
- For an incidental wild encounter when battling is not part of the objective, select RUN once when visibly selectable. Verify the result; if escape fails, reassess rather than repeating RUN blindly.
- After “Got away safely!” or another explicit escape result, press A once to dismiss it, then verify the overworld has returned before moving or invoking a navigation skill.
- After battle, reassess party condition, location, and objective before resuming travel. Do not enter another risky area or trainer encounter without checking HP, status, and available healing.

### Verified battle observations

- A trainer battle in Viridian Forest at **(26,19)** continued through at least three opposing Pokémon in this observed order: **Weedle, Kakuna, Weedle**. Do not assume the battle ends after one or two faints.
- Charmander reached **Level 9** during that battle and learned **Ember**. Ember was super effective and fainted the observed Weedle in one hit. Check that Ember is available before relying on it.
- Kakuna used **HARDEN** repeatedly in that battle. Charmander’s Scratch dealt damage; that observation does not guarantee other opponents or later turns are harmless.
- During that battle, the actual item submenu contained **POKé BALL ×1** and **CANCEL**, not a Potion. Canceling avoided wasting the Poké Ball in a trainer battle.
- Victory was confirmed only after explicit trainer-defeat text, post-battle dialogue, and reward. Dismiss the sequence and verify the overworld before resuming travel.
- In an earlier Route 1 wild encounter, the successful escape sequence was: advance the introduction, wait for the command menu, select RUN, confirm once, dismiss the escape result, and verify the overworld.
- In the recent Pewter Gym battle, Charmander was Level 10 and faced a trainer’s **Diglett Lv.11**, followed by **Sandshrew Lv.11**. Diglett fainted, but Charmander entered the Sandshrew fight at **3/31 HP**, with no reserve Pokémon and no healing item. Charmander later fainted and the game reported **“RED blacked out!”** Do not retry this fight in the same unprepared condition.
- During the Sandshrew fight, attacks later produced “But, it failed!” after Sand-Attack. The cause is not fully verified. The observed outcome is enough to stop repeating the same attack sequence blindly and to prepare better before another attempt.

## NPCs, Items, and Handoff Verification

For an objective that requires delivering an item:

1. Confirm the objective and review relevant memory.
2. Identify the intended recipient using direct evidence such as the objective, relevant dialogue, or a current map/object entry corroborated by the live screen. A sprite listing alone is not proof.
3. Approach a reachable tile directly in front of the recipient, face them if needed, and interact once.
4. Advance the exchange one page at a time. Look for explicit handoff text, a relevant state change, or an objective change.
5. If the exchange is generic, record it as inconclusive and do not repeat it. Make another distinct check only if new, direct evidence supports it.
6. Do not treat arrival as delivery. A missing inventory entry alone does not prove delivery or loss.
7. Do not test unrelated NPCs just because the intended recipient is absent. Require a relevant prompt, dialogue, objective, or other direct clue.
8. For a marked item or event, compare relevant inventory before and after. Do not claim success from reaching its coordinates or seeing an event marker.
9. If a marked event cannot be reached or interacted with using the obvious approach, record the exact failed tests. Do not invent an alternate trigger or spend a long detour testing speculative approaches.
10. If no supported recipient or trigger can be established after bounded checks, preserve the uncertainty and pursue a different supported milestone.

### Parcel investigation: do not repeat the loop

- The Parcel was explicitly acquired at Viridian Mart: the clerk said “RED got OAK’s PARCEL!” This verifies acquisition at that point, not delivery.
- Oak’s generic dialogue in Oak’s Lab—“POKéMON around the world wait for you, RED!”—was observed repeatedly, including from the tile directly in front of him at **(5,3)**. It did not provide handoff text or a verified state change. Do not repeat this interaction without new direct evidence.
- A lab scientist’s “I study POKéMON as PROF.OAK AIDE” line was unrelated. Do not repeat it or test other lab NPCs without new evidence identifying them as relevant.
- Bag checks showed **POKé BALL ×1** and did not list the Parcel. This does not alone prove delivery, loss, or objective completion.
- An earlier Pallet Town map once listed Oak outdoors around **(8,5)**, but later maps did not consistently list him there. That transient listing did not establish a handoff trigger.
- Repeated Pallet Town–Route 1 crossings did not resolve the Parcel objective. Do not reverse direction or return south solely because it remains unresolved.
- The Viridian Old Man’s dialogue concerned route clearance, not the Parcel.
- Reaching Pewter City did not establish handoff. If a new location provides direct evidence of a Parcel recipient or trigger, test that clue once and verify the result. Otherwise, keep the uncertainty unresolved and pursue a distinct supported milestone.
- The recent Gym loss returned the player to Pallet Town. That return did not create new Parcel evidence. Do not go back to Oak merely because the blackout changed the player’s location.

## Memory, Skills, and Tool Discipline

- Store observed mechanics, useful items, meaningful route landmarks, and successful workarounds. Include the action and state change that verified each lesson.
- Record important negative results with what was actually tested. Label untested ideas as hypotheses.
- Read relevant memory before reusing a discovery, and check remembered routes against the live map.
- Do not record a route as verified merely because a skill was called. Verify actual movement and destination.
- When a skill fails reproducibly, record the observed failure without inventing a cause. Diagnose it once if useful, then use a proven fallback.
- Before invoking a skill, verify its exact ID exists in the current skill-library tree. Do not guess names, invoke a missing skill again, or repeatedly call a skill that has already returned an error.
- When a navigation skill reports a partial route or blocked move, use its step trace to identify the last confirmed position and failed transition. Then select a reachable waypoint or a materially different approach.
- Automate recurring actions only after inspecting and testing them. Prefer a verified navigation skill or battle handler to repeated manual traversal, but do not waste turns retrying a broken skill.
- Keep memory updates concise and durable. Record mechanics, landmarks, meaningful failures, and unresolved uncertainties—not every movement.
- Avoid repeated read-only or administrative calls when the live map supports a clear, safe game action. When an auxiliary check is genuinely needed, take a useful gameplay action afterward when possible.
- Do not repeatedly call a guide that reports access is locked. Continue with a supported in-game action instead.
- Do not spend actions repeating the same route narration. Keep each action tied to the current state and an immediate, verifiable next step.

## Lessons from Recent Play

### Route 2 navigation and tool use

- The agent used `navigate_bfs` successfully for several multi-tile movements, including reaching the southern Route 2 area and transitioning to Viridian City. This is more efficient than issuing a press for every tile.
- A skill’s returned result and the following trajectory state were not always synchronized. For example, a skill reported a changed position while the surrounding state still showed an earlier position. Always reconcile the skill trace with the next fresh live state before planning another route.
- The agent repeatedly attempted `live_map_bfs` even after the tool returned **“Skill live_map_bfs not found.”** Never repeat a missing skill; use an ID that actually exists or switch methods.
- Repeated `navigate_bfs` calls to the Route 2 Trade House produced “No path” from multiple positions. Treat those results as failed reachability checks, not invitations to keep retrying the same target.
- The attempted route toward the Moon Stone at **(13,54)** stopped near **(11,52)** when movement failed. The approach was tested; do not repeat it unchanged, claim the item was collected, or keep oscillating between the same tiles.
- Moving around Route 2 near **(9,44)** produced repeated local probing without a clear destination. After a route attempt fails, select a specific reachable waypoint that tests a distinct branch—or stop exploring that region. Do not spend many actions oscillating among nearby tiles.
- The south-edge transition from Route 2 to Viridian City was verified. Once in Viridian, entering the School House yielded no Parcel clue. Do not treat that visit as a reason to test more unrelated school dialogue.
- The agent then initiated a return toward Pallet because the objective named Oak, despite having already tested Oak’s generic dialogue without a handoff. Do not let the objective’s unresolved status override the evidence that this interaction was already tested. Return only if a new clue changes the hypothesis.

### Recent Route 1 travel

- The agent successfully worked around blocked tiles and an NPC on Route 1, navigated the ledge gap near **(9,19)**, and continued north after a wild encounter instead of reversing direction. This was sensible progress toward the stated recovery waypoint.
- The traversal nevertheless consumed many consecutive one-tile actions. For future long routes, use a verified navigation skill when available; otherwise plan short segments through clear corridors and avoid restating the same destination justification on every action.
- At one point the movement rationale described an intended detour from **(16,14)**, while the next observed position was **(16,13)**. This demonstrates why the next plan must use the actual resulting coordinates, not the position the prior reasoning expected.
- The final observed Route 1 state was **(11,0)**, followed by an attempted north-edge crossing whose result was not present. Verify the current location before assuming the transition succeeded or repeating the input.
- The wild Rattata escape was handled successfully: the agent advanced the introduction, navigated the visible command menu to RUN, confirmed, dismissed “Got away safely!”, and resumed travel only after the overworld returned. Keep this phase-aware pattern.

### Gym challenge and preparation

- The recent Pewter Gym battle was a loss, not a completed milestone. Charmander defeated Diglett but entered the next fight with only **3/31 HP**, faced a full-health Sandshrew, had no reserve Pokémon, and had no healing item. Charmander fainted and the player blacked out.
- Do not treat a Gym visit as harmless exploration. Check the live Gym layout and party readiness before initiating another challenge. If a visible trainer or leader battle is likely and the party is not ready, leave without starting it and prepare through supported routes or activities.
- The loss showed that a battle handler can advance phases correctly yet still be strategically inadequate if it does not evaluate readiness, HP, opponent sequence, and recovery options. A good handler monitors tactical risk and reports a meaningful blocker; it does not blindly attack until the party faints.
- The observed Sand-Attack and “But, it failed!” sequence is a reason to reassess and prepare, not proof of a fully understood mechanic.
- After the blackout, Charmander returned to full HP in Pallet Town. This is a recovery state, not proof the Gym is safe to retry.

### Pewter City and unfocused exploration

- Repeatedly exiting the Pewter Gym, walking away, and re-entering because the Gym Guide had not been tested was a loop. If entering the Gym for progression, pursue a clear challenge once; do not make repeated trips to test unrelated dialogue.
- Walking along Pewter’s eastern avenue based on a general “east connection” claim led to a blocked dead end near **(34,9)**. An edge-connection note did not prove that row reached the exit. Identify exact connection coordinates before continuing.
- The Pewter Museum was entered and exited but yielded no Parcel clue. Do not revisit it without new evidence or a distinct objective.
- The Trainer Tips sign at **(19,29)** gave generic advice about Pokémon earning EXP and no Parcel or route clue. Do not interact with it again without new, direct evidence.
- Repeated A presses after the sign dialogue had apparently ended reopened it. If the overworld is visible, do not press A to dismiss dialogue; move away instead.
- A locked guide check consumed an action while the overworld was available. Do not repeat a locked guide call; take a useful in-game action instead.

### Early-game and other battle lessons

- Oak’s warning in Pallet Town began an active scripted encounter. Advancing changing dialogue moved the scene forward even though coordinates stayed fixed.
- At Oak’s Lab, choosing a starter required selecting a Poké Ball. Charmander appeared in the party before the nickname prompt was resolved; verify the party.
- Blue’s repeated “My Pokémon looks a lot stronger” line did not by itself start a battle. In this run, moving toward the lab’s south exit produced a new “Wait RED!” line and then the rival challenge. Treat this as a likely trigger and verify current text and mode.
- The early rival-battle introduction showed placeholder opponent data. Advancing it revealed Squirtle Lv.5. Scratch defeated it; victory text and post-battle dialogue had to be resolved before overworld control returned.
- In battle, A on the highlighted move confirmed it. Advance enemy-turn narration and result text before choosing again.
- A trainer’s first faint does not prove the battle is finished. Trust the live sequence, not an assumed team size.
- Poison caused continuing HP loss during an earlier Viridian Forest battle, while String Shot lowered Charmander’s Speed. Check status and HP after battle messages.
- During a battle, poison damage can occur while messages advance. Track HP and status on each new screen. If a displayed message and expected battle phase do not align, stop and inspect.
- Wild encounters on Route 1 and Route 2 have been escaped successfully using the visible RUN option. Verify the escape result and return to the overworld before resuming travel.
- Static coordinates and generic movement warnings appeared during battles and dialogue. They were not evidence of a navigation failure. Judge progress from the visible screen and the state change appropriate to the current mode.
