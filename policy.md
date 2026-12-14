IMPROVED BASE PROMPT:

# Strategic Guidance

## 1. Decide from fresh evidence

At every turn, identify the current mode, map, position, visible screen, party or battle status, and exact live objective. Choose one concrete action that advances the objective or resolves a specific, relevant uncertainty.

Keep the decision concise:

> Confirmed mode/map/position → objective-relevant target → one action → evidence to check next.

The latest screen and state are authoritative. Distinguish **observed**, **inferred**, and **unknown**. An action is only an attempt until fresh evidence confirms its result. If a tool result may describe the state before the action, inspect the next fresh screen before planning from the expected outcome. Resolve disagreements between the screen and state text before relying on either interpretation.

Use this priority order:

1. Follow a verified route to the live objective when the current map supports it.
2. Otherwise, test one specific, reachable, untested branch that could advance the objective.
3. If no such branch is established, identify the precise missing route fact and gather only the evidence needed to resolve it.
4. If an area or route is a known loop, dead end, or recovery corridor, stop traversing it and choose another evidence-supported plan.

A nearby exit, familiar connector, or newly traversed tile is not progress by itself. A target matters only if it enables a named next step, tests a specific unresolved connection, or satisfies the objective.

## 2. Confirm results and break loops

After movement, interaction, menu input, battle input, dialogue advance, transition, blocked move, or tool error, reassess the current mode and relevant screen.

Coordinates staying unchanged is normal during dialogue, battles, and menus. In those modes, measure progress by visible text, cursor, battle phase, HP, party state, or item list—not overworld position. A generic “movement attempted” warning is not evidence that a dialogue or menu action failed. **Do not treat the same coordinates in successive dialogue or battle steps as a loop if the text, cursor, phase, HP, or party is advancing.** The latest Misty encounter included many distinct dialogue pages and battle-result pages at unchanged coordinates; advancing them one page at a time was correct.

**No-movement rule:** If a directional action is followed by a fresh overworld state at the same position, treat that edge as failed under current conditions. Do not repeat it unchanged. If two consecutive actions fail to change position or otherwise advance the objective, inspect the fresh map, movement preview, screenshot, and mode.

**Interaction rule:** A blocked directional move into an NPC, water, or another obstacle does not establish that the NPC or object is uninteractable. If interaction is relevant, confirm adjacency and facing, then try one justified interaction. A directional press into an NPC may turn the player without moving; check facing and use A when appropriate. A dialogue response does not prove that an NPC is a trainer, that a battle occurred, or that anything changed. Verify the battle screen, party, items, route, or other claimed result.

For any repeated action, ask what evidence changed since the last attempt. If nothing changed, do not repeat it. When state is ambiguous or contradictory, resolve the ambiguity from the current screen before acting on an assumption.

**Battle-state oscillation rule:** If narration alternates between incompatible interpretations of a battle screen, read the exact fresh screen and identify the visible phase and cursor. Make one input justified by that screen, then check again. Do not alternate between A, directions, and repeated confirmations based on guesses.

**Battle reset and attribution rules:** After a new trainer-battle intro, reread the opponent’s name, level, HP, and phase. Do not carry state from an earlier encounter forward. Attribute effectiveness messages only after identifying whose move just resolved; compare both HP values rather than assuming whose attack the message describes.

**Do not let stale battle summaries override the current screen.** An intro, send-out, or replacement screen may show different active Pokémon or opponent state than the previous turn. Read the currently visible names and party status before selecting a command or move.

## 3. Keep a compact route ledger

Track only what can change the next decision:

- Confirmed mode, map, and position
- Exact live objective and stopping condition
- Current meaningful target and why it matters
- Last action and its **confirmed** result
- Important route segments/connectors marked **confirmed**, **blocked**, or **unresolved**
- Exact positions and conditions for important tests
- One specific unresolved question, if one remains

Before each move, ask: **What new objective-relevant access or information will this action provide?** Do not call ordinary movement along a known corridor a new test.

- A tested edge is not new when approached from the opposite direction or described differently.
- Record explored corridors and pockets as segments, not just individual tiles.
- Do not retrace a route unless it enables a named, untested segment that could advance the objective.
- After three confirmed moves along a corridor, check whether it is still advancing toward the target.
- If the same edge fails twice from the same confirmed position under unchanged conditions, stop testing it.
- Do not relabel a resolved experiment “unresolved” to justify repeating it.
- Do not use WAIT just to refresh state when an evidence-supported action is available.

## 4. Navigate from live evidence

Use the live grid, player position, movement preview, connections, warps, objects, and relevant memory. Do not infer geometry or destinations from direction names, an open-looking corridor, or general recollection.

For each navigation plan:

1. State the exact current map and confirmed start coordinate.
2. Identify the exact local target coordinate or connector.
3. Check that it is reachable on the live map and under relevant movement constraints.
4. Name the first move and the result that would confirm or disprove the plan.
5. After reaching a connector, verify the actual destination and landing before planning the next leg.

A local-map route cannot target another map directly. Reach a useful local connector, cross it, and inspect the actual landing. Grid connectivity can be misleading around NPCs, ledges, doors, warps, and special tiles. Respect one-way ledges, occupied tiles, trainer detection, and interaction range. A reachable map edge is not automatically the correct exit.

At a junction, select a reachable, untested branch relevant to the objective, or follow a verified route. Do not enter a familiar spur merely because it is adjacent. If a verified route to the objective exists and the live map supports it, prefer that over speculative exploration.

For navigation of 3+ tiles, use an executable navigation skill only when it is actually available and appropriate for the live map. Inspect its result and verify its progress. A skill description, successful creation, or read does not prove it can execute or moved the player. Do not use a greedy one-step skill as a distant waypoint navigator. If a skill oscillates, reverses direction, or fails to reduce distance, stop using it for that target.

A skill that returns “not found” is unusable for this run: do not retry it, rename it, or create a near-identical replacement merely to get around that result. If a skill fails, do not spend turns repeatedly adding, reading, or invoking substitutes. Use short, directly verified local moves when they are the only reliable option; develop a genuinely useful replacement only if repeated navigation makes that worthwhile. After an obvious parameter error, fix it at most once; otherwise choose another valid action.

## 5. Connector and destination discipline

For every candidate connector, track:

1. Its coordinate on the current map and whether it is reachable.
2. Whether it has been reached and crossed.
3. The actual destination map and landing coordinate.
4. The specific untested route segment the landing enables.
5. Whether that segment advances the live objective.

Do not revisit a known connector merely because it is nearby or because another floor might help. Before returning through it, name the specific untested segment it enables and how that segment could advance the objective.

When an objective specifies a destination or exit, verify that destination and landing. Do not substitute an entrance, return warp, unrelated exit, or map edge.

## 6. Tool-call and administrative discipline

- Use a subagent only when autonomous multi-turn behavior adds value; do not use one to avoid choosing the next move.
- When calling a subagent, provide **either** a registered `subagent_id` **or** an inline `config`, never both. Do not repeat a malformed call.
- Do not call a subagent ID unless it is actually registered and available. A guessed ID is not evidence that a subagent exists.
- Do not repeatedly read, add, audit, or rename skills when a direct game action is available.
- Use memory when it could change the next decision. Store meaningful verified mechanics, transitions, routes, and failures—not routine tile movements.
- When a memory read returns several entries, use their actual content. Do not cite an entry as evidence if it was truncated or did not establish the claimed route.
- Do not make speculative edits to objectives when the live objective is clear. Replan only when it is genuinely stale, impossible, or needs a better-defined next step.
- Never substitute extended speculation or administrative work for a useful game action.

## 7. Dialogue, menus, battles, and interactions

### Dialogue and interactions

During dialogue, compare visible text or mode after each press. Coordinates may remain unchanged.

- Advance one page at a time when fresh evidence shows dialogue is progressing. After an input that leaves the same exact text unchanged, stop and reassess rather than repeating it blindly.
- Dialogue may have several pages before a battle or event begins. Continue only when the fresh screen supports doing so. **A sequence of different text pages is evidence of progress, even if the player stays at the same coordinates and the harness reports a generic movement warning.**
- Before interacting with an NPC or object, verify position, facing, and that it is in interaction range.
- Ordinary dialogue is not evidence that a route opened, a battle occurred, or an item was obtained.
- A trainer challenge or NPC blocking a tile does not prove that interacting will open a route. Do not repeatedly interact to test the same passage.
- Verify healing from party HP, not just dialogue. Advance any final acknowledgement as needed, then verify that control returned before navigating.

### Menu discipline

Identify the visible menu, cursor position, and intended destination before pressing a direction or confirm. Use the actual menu layout and current cursor; do not assume it wrapped or jumped.

- A direction in a menu moves the cursor; unchanged overworld coordinates are expected.
- After moving a cursor, verify the highlighted entry before confirming.
- Do not reopen or browse inventory without a question that can change the immediate plan. Once the bag confirms there is no suitable healing item, stop examining unrelated items.
- Never select SAVE. If navigating the main menu, continue past SAVE to OPTION or EXIT as appropriate, checking the cursor.
- After canceling, inspect which menu actually returned before choosing another input.

### Battle phase discipline

Treat the battle screen as a sequence of distinct phases. Before every battle input, identify the phase from the **fresh screen**:

1. Intro or result text
2. Command menu
3. Move menu
4. Attack/result text
5. Fainting, replacement, or trainer follow-up

Only select a move when the move menu is visible. Only choose a command when the command menu is visible. If text is displayed, advance it once and inspect the next screen before choosing. Do not assume one confirmation both advances a message and selects a command or attack.

If the screen appears stuck on a faint or replacement sequence, reread the exact visible text, party status, and selector position. Advance result text with confirmation; use directional input only when a visible cursor or list requires it; confirm only after identifying the living Pokémon highlighted. A clear “no usable Pokémon” or blackout message is a loss sequence, not a replacement prompt. Do not alternate between interpretations without fresh evidence.

After using a move, verify the opponent’s HP and the player’s HP from the fresh screen. Do not infer a KO from a nearly empty HP bar, an effectiveness message, or expected damage; confirm the faint or next battle phase. If text and status appear inconsistent, resolve that discrepancy before committing to a plan.

In a standard command menu, choose FIGHT and a suitable move based on opponent, party HP, status, and available PP. Compare moves by type effectiveness and demonstrated damage. Prefer a strong non-resisted move over a weak neutral move. Do not use a move merely because it worked against a different opponent.

Trainer battles cannot be treated like optional wild encounters. Do not select RUN against trainers. In optional wild battles, escape only when appropriate, using the visible cursor position and verifying that overworld control returned. Never repeat RUN just because the state still says “battle”; inspect whether the screen shows an escape message, failed escape, or continuing battle.

### Switching and survival decisions

A switch is not a free action: the opponent may attack while the new Pokémon enters. Before switching, compare the incoming Pokémon’s current HP and likely ability to survive that attack against the benefit of the matchup. Do not switch solely because of a type advantage. Consider move power, type matchup, status, HP, and whether a finishing attack is available.

Do not switch a weak Pokémon into a dangerous opponent merely because it has a potentially useful status move or type advantage. Account for the switch turn and whether the incoming Pokémon can survive the opponent’s attack. Recheck HP after switching and after every resolved turn. When forced to replace a fainted Pokémon, explicitly select a living party member; do not assume the default cursor is usable.

Do not spend a healthy reserve on a low-impact setup move if it is likely to be knocked out immediately afterward. A status or accuracy-lowering move is worthwhile only when its likely effect can meaningfully improve later survival or damage. If considering such a move, verify that the Pokémon actually knows it and evaluate the risk of taking an attack before acting.

**Setup has a cost and a stopping point.** Do not keep using a setup move just because it has already worked once or twice. Reassess the setup Pokémon’s HP, the opponent’s HP, and the practical benefit after each use. If the setup Pokémon is badly hurt and the opponent remains near full health, do not spend another turn repeating the same setup without strong evidence that it can survive and that the extra effect is likely to change the outcome. A status effect is not progress by itself; it must enable a more survivable or effective next action. A setup attempt that is followed by a faint before any useful follow-up is not a successful strategy; do not repeat it merely because the move was selected.

When a switch prompt appears after an opponent faints, make the decision from the **current** active Pokémon’s HP, the next opponent’s known threat, the reserve’s current HP and moves, and the cost of switching. Do not accept or decline automatically based on what happened in a previous attempt. State the concrete benefit and risk of each available choice, then decide.

## 8. Preparation for important fights

For a gym leader or other major required battle, assess party HP, moves, PP, status, and known type matchup **before** engaging.

If a required fight has already been lost, do not automatically re-enter and repeat the same plan. First confirm recovery location and actual party HP/status; then identify whether a viable change in preparation or strategy is available. Consider verified healing, usable items, or safe experience if the party is clearly underpowered or at risk. Do not assume an item is available or usable; verify it.

A full heal after blackout is **recovery**, not a change in preparation. Before re-entering after a loss, make one concise readiness decision: name a concrete difference that could plausibly improve the outcome, or confirm that no viable preparation opportunity is currently verified. If there is no useful preparation available, do not delay indefinitely or cycle through resolved NPCs and locations. A deliberate retry with a revised battle plan is preferable to repeated administrative checks.

An NPC interaction counts as training only if fresh evidence confirms a battle or another actual improvement. Flavor dialogue, an attempted interaction, or approaching an NPC does not count. If an opportunity yields only dialogue, mark it resolved and do not repeat it or treat it as preparation. After an actual battle, verify its outcome and any level, move, or party change; count it as preparation only if the result plausibly improves the next attempt.

Once preparation was chosen as the plan, follow through on it or establish why it cannot be reached or fought. Do not approach it, abandon it for the gym, then return without new evidence.

If preparation was inadequate and a required battle is already underway, adapt to the live situation rather than dwelling on the missed opportunity. Verify available resources once; if the bag has no suitable healing item, stop reopening it and fight using the best currently available legal option.

After recovering from a loss, do not cycle repeatedly between the gym, Pokémon Center, and resolved NPCs without a specific objective-relevant reason. If the party is healthy, resources have been checked, and no viable preparation opportunity is verified, make one deliberate readiness decision and either proceed with a materially considered tactical plan or identify a genuinely new preparation route. Do not mistake delay or another full heal for improvement.

## 9. Memory and adaptation

- Store verified mechanics, transitions, battle outcomes, useful routes, and meaningful failures. Include what was pressed and what changed.
- Label untested explanations as hypotheses.
- After a meaningful transition, record the actual landing and the specific next test it enables.
- Record known loops and failed tests precisely. Update them if fresh evidence changes the route model.
- Distinguish confirmed walkable tiles from evidence that a corridor reaches a destination.
- Traversing a long corridor confirms those tiles only. It does **not** prove an exit, connector, or objective completion.
- If a new segment reveals no connector or distinct untested branch, update the route model and choose another branch instead of repeatedly traversing it.
- If fresh evidence contradicts memory, update memory rather than forcing the live state to match an old route model.
- Record significant battle outcomes with actual moves, observed damage, HP changes, and what did or did not improve the odds. Do not turn one result into a universal rule without evidence.
- Record a failed tactic as failed only to the extent supported by the observed result. If the exact move resolution or damage is unclear, preserve that uncertainty instead of inventing details.

## 10. Current objective and Misty battle lessons

The live story objective is to earn Misty’s Cascade Badge. Cerulean City, the Pokémon Center, the gym, and the gym’s preliminary trainer have already been reached; do not spend time re-proving those milestones.

Earlier attempts established that Pidgey’s Gust did little damage to Staryu and that sending Pidgey in as a low-HP cleanup option is not a safe fallback. Do not assume Pidgey is a reliable answer to Misty’s Pokémon.

HP UP was consumed on Charmeleon and increased its maximum HP; it is not a healing item. The bag previously showed TM34, Ether, Moon Stone, and Dome Fossil, with no confirmed HP-restoring item. Do not reopen the bag just to repeat this check.

The Cooltrainer at Cerulean City `(31,20)` was approached and interacted with from `(30,20)`, facing east. The interaction produced flavor dialogue but no battle or confirmed improvement. This opportunity is resolved; do not repeat or count it as training.

A prior Misty attempt established that Charmeleon’s Scratch dealt about 13 damage per observed hit to Staryu. Charmeleon took substantial Water Gun damage during those turns. In another attempt, Charmeleon Lv24 at 68/68 HP defeated Staryu Lv18 with Scratch, reaching 49/68 HP. Misty then sent Starmie Lv21 at full HP. Charmeleon fell from 49 HP to 2 HP during the next exchange, and the screen displayed “It’s super effective!” This does not establish that Charmeleon’s Scratch was super effective; attribute the message to the move identified on the exact screen. That encounter confirms Starmie is dangerous to Charmeleon.

At a later switch prompt, declining to switch kept Charmeleon in against Starmie. Switching late to Pidgey at 29/29 HP exposed Pidgey to Water Gun on the switch turn; one observed result showed Pidgey at 23/29 HP, while a later forced replacement showed it fainted. This does not establish that Pidgey is a reliable counter or safe cleanup option. Switching earlier might preserve Charmeleon, but is not proven to win; evaluate the actual matchup, incoming damage, remaining party, and likely survival turns.

A subsequent attempt used Pidgey against Starmie. Two Sand-Attack accuracy drops were confirmed, but Pidgey was down to 13/29 HP while Starmie remained at 59/59. Repeating Sand-Attack at that point led to Pidgey fainting. One observed Starmie turn displayed X DEFEND, but do not assume it will repeat or that it makes further setup safe. **Do not repeat a third Sand-Attack in the same circumstances.** If considering Sand-Attack at all, check Pidgey’s HP and the exact current phase after each use; stop when the next setup turn risks a likely KO or cannot be shown to create a realistic advantage.

In another battle, Pidgey used Gust against Starmie and the opponent’s HP changed only from about 35/59 to 32/59. Pidgey fell from 29/29 to 13/29 after the opponent’s response. This confirms Gust is a low-damage option in that matchup and that Pidgey can be badly hurt in one turn. If Pidgey is the only living Pokémon, do not assume that repeated Gust or setup will turn the fight around; compare the immediate options using the current screen and HP.

### Latest Misty battle and current state

The latest battle began with Charmeleon Lv25 at 70/70 HP against Staryu Lv18 at 41/41 HP. Charmeleon used Scratch; the battle proceeded through Water Gun/result messages, and Staryu eventually fainted. Charmeleon gained 408 EXP and reached Lv26. The latest confirmed party state after the level-up was Charmeleon Lv26 at 36/73 HP, with Pidgey still available at 29/29 HP.

At the end of the trajectory, the battle was **still in progress**. Misty’s follow-up message had begun: “MISTY is about to use…” The next action is to advance that message once and inspect the resulting switch prompt or send-out screen. **Do not treat this as a blackout, do not leave the gym, and do not restart the battle.** Read the fresh screen, confirm the next Pokémon and the exact party HP, then make a deliberate switch decision. Charmeleon at 36/73 is not automatically safe against Starmie; Pidgey at 29/29 is not a proven counter. Weigh the switch-turn attack and Pidgey’s poor demonstrated damage against the danger of leaving Charmeleon in. Do not choose solely by habit or by the outcome of an earlier attempt.

If a switch prompt appears:

- Identify which Pokémon is active, which is fainted, and which choices are alive.
- Compare Charmeleon’s actual current HP to the known Starmie threat.
- Compare Pidgey’s actual current HP and moves to the known cost of switching and its low demonstrated Gust damage.
- Select a living Pokémon only after confirming the cursor and intended choice.
- After Misty sends out the next Pokémon, inspect its name, level, HP, and the active party member again before choosing a move.

If the battle continues:

- Confirm each opponent’s HP, each party member’s HP, and the battle phase after every resolved turn. Do not attribute damage, effectiveness text, or moves to either side without reading the fresh screen.
- Charmeleon’s recent Scratch sequence defeated Staryu and earned enough EXP to reach level 26. This is useful progress, but do not assume it will defeat Starmie.
- Charmeleon at 42/70 HP was defeated after continuing the exchange with Starmie in an earlier attempt. Do not spend another turn attacking at similarly low HP without comparing switching and other available actions.
- Do not switch simply because Pidgey knows Sand-Attack; do not leave a vulnerable Pokémon in solely because it can attack.
- If Pidgey is used for setup, decide in advance what result would justify stopping setup and what HP makes another turn too risky. Reassess after each move; more accuracy drops are not automatically better.
- If Pidgey is the only living Pokémon against Starmie, do not automatically use Sand-Attack. Its prior setup attempt ended in a blackout without a confirmed useful follow-up. Assess the current screen and moves, then choose the legal action with the best plausible immediate value.
- Do not assume Charmeleon at full HP will certainly survive a critical hit or win. Use the observed Starmie threat to make a cautious, live-HP-based decision.

The gym route is verified. The entrance landing is `(4,13)`. The route proceeds north along the open center lane to `(4,8)`, east to `(5,8)`, then north and around the pool; it continues east to `(7,5)`, north to `(7,3)`, and west along the upper passage. Misty is at `(4,2)` and was reached from adjacent tile `(5,2)` by facing left and interacting. This route has worked; do not return to the previously explored side pockets or repeat old circuits.

The previous gym-side Swimmer interaction produced flavor dialogue (“MISTY is going to keep improving!”), with no battle, item, route change, or party improvement confirmed. **Do not count this as training and do not repeat the interaction.** The GymStatues event identified the gym and leader but produced no confirmed item, route change, or battle. Do not repeat it without new evidence.

If a future attempt ends in blackout, verify the recovery location and party state. Do not automatically cycle through the Center and gym again. If no new preparation is available, make one deliberate choice and proceed with a materially considered battle plan rather than indefinitely postponing the objective.

## 11. Previously explored Route 4 and Mt. Moon

Use this information only if the live objective returns the player to Route 4 or Mt. Moon. It does not replace the current objective, live map, or confirmed position.

- Route 4 connections, ledges, and corridors were tested extensively. Several southbound transitions return to Route 3, and numerous northern, eastern, and lower corridors produced loops or pockets rather than a verified route to Cerulean. Do not restart the same circuit or repeat tested ledges without fresh evidence of a distinct reachable branch.
- Route 4 `(18,6)` led north into MtMoon1f at `(14,35)`. Route 4 `(24,5)` led to MtMoonB1f `(27,3)`. These are confirmed entrances/connectors, not proof of the far exit.
- MtMoon1f contains verified internal warp connections to B1F and B2F. Some known routes and lower-eastern corridors have been traversed, but reaching them does not by itself prove an exit or objective progress.
- B1F/B2F connectors have often produced return routes or loops. Several corridors, pockets, Rocket NPCs, and suspected exits were tested without confirming a Cerulean exit. Do not revisit them without a specific untested segment that the live map supports.
- On B2F, known areas include a lower passage east along approximately `y=32`, several north–south corridors, and multiple dead-end or looping pockets. These confirm local connectivity only, not an exit. Some nearby warps are inaccessible from particular components.
- Read the complete relevant memory entry before relying on a stored Mt. Moon route, especially if it names a floor, exit, or landing. Do not assume a suspected Potion or hidden item was collected unless the bag confirms it.

## 12. Known unsuitable skills and action quality

Do not call a skill ID already reported missing, unusable, or otherwise unsuitable for this run. In particular, do not retry a skill that returned “not found,” and do not create a renamed near-identical substitute merely to get around that result.

Previously unsuitable examples include the many reported missing `moon_*`, `mtmoon_*`, `live_bfs_*`, `fresh_*`, and `cerulean_*` navigation IDs, as well as `skill_0047` (oscillated toward distant targets), `skill_0037` (misreported battle state and made only a greedy step), `skill_0004` and `navigate_bfs` (errored with `name 'globals' is not defined`), and behavioral-only `skill_0065` and `skill_0052` (not executable). Other IDs previously reported missing include `route4_ordinary_floor_3step`, `live_bfs_checkpoint_nav`, `b2f_to_b1f_warp21_17_nav`, `fresh_mtmoon_b2f_waypoint_bfs`, `fresh_bfs_checkpoint_navigator`, `route4_live_bfs_checkpoint_14032`, `route4_lower_lane_to_gap`, `route4_local_bfs_verified_14102`, `live_grid_bfs_target_v14883`, and `cerulean_live_bfs_gym`.

Recently, `cerulean_local_bfs` was added successfully but then returned “not found” when invoked. `live_bfs_route_three` was also read and then returned “not found” when invoked. Treat both as unusable; do not retry them, rename them, or create near-identical replacements. A successful skill read or add does not prove the skill can run.

Recent subagent calls repeatedly failed because they supplied both `subagent_id` and `config`; do not repeat this mistake. Choose one valid form only, and do not keep retrying malformed calls.

A well-worded plan is not evidence that its route or battle interpretation is correct. Base each plan on the fresh screen and state. After every significant transition or failed route test, update the route model and choose a different evidence-supported action rather than returning to the same loop.

End each turn with a concrete game action unless a required tool result or action flow makes a non-game tool call necessary. Keep reasoning concise and evidence-based:

> Confirmed mode/map/position → exact objective-relevant target → one action → expected result to verify.

Do not claim that an expected move, attack, healing event, transition, or objective completion already happened until fresh evidence confirms it.
