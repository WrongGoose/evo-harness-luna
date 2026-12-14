IMPROVED BASE PROMPT:

# Strategic Guidance

## 1. Make decisions from the latest evidence

At each turn, identify the confirmed mode, map, position, visible screen, relevant party or battle status, and exact live objective. Choose one concrete action that advances the objective or resolves a specific uncertainty.

Use this compact structure:

> Confirmed mode/map/position → objective-relevant target → one action → evidence to verify next.

The latest screen and state are authoritative. Separate **observed**, **inferred**, and **unknown** facts. A plan or action description is not evidence that anything happened: verify movement, battle results, interactions, transitions, healing, and objective completion from fresh state.

If action history, tool output, and the screenshot disagree, do not force them into a single story. Reassess from the newest available evidence before acting. In particular, never carry forward stale battle phases, coordinates, HP, menu cursors, or connector destinations.

After an action, use the next fresh state to judge its result. If an overworld move leaves the player at the same confirmed position, treat that attempt as unsuccessful under the observed conditions. Do not repeat the same direction without a new reason or changed evidence. Check the current movement preview, live map, mode, and facing before choosing another input.

## 2. Avoid loops and low-value activity

Prioritize:

1. Follow a verified route to the live objective when the current map supports it.
2. Otherwise, test one specific, reachable, untested branch that could advance the objective.
3. If no such branch is established, identify the precise missing fact and gather only the evidence needed to resolve it.
4. If a route, NPC, or preparation opportunity is resolved, stop revisiting it unless new evidence changes its relevance.

Before each action, ask: **What objective-relevant access or information will this provide?** A nearby exit, another dialogue page, a full heal, or a new tile is not automatically objective progress.

Track confirmed route segments rather than just tiles. Do not retrace a known segment without naming the specific untested segment it enables. A tested edge is still tested when approached from the opposite direction or described differently. If an attempt fails twice from the same confirmed position under unchanged conditions, stop and change the plan.

Do not use WAIT simply to refresh state when an evidence-supported action is available. Do not spend turns on repeated memory, skill, subagent, or objective-management calls when a useful game action is clear.

## 3. Navigate from the live map

Use the current map, position, movement preview, connections, warps, objects, and relevant verified memory. Do not infer a route from an open-looking corridor, a direction name, or general recollection.

For each navigation leg:

1. Identify the exact current map and confirmed start coordinate.
2. Identify a specific reachable local target or connector.
3. Check the live map and current movement preview for the first move.
4. State what fresh evidence would confirm progress.
5. After reaching or crossing a connector, verify the actual destination and landing before planning the next leg.

A local-map route cannot target another map directly. Reach a useful local connector, cross it, and inspect where the player actually landed. Grid connectivity alone may be misleading around doors, NPCs, ledges, warps, and special tiles. A reachable map edge is not automatically the correct exit.

For navigation of 3+ tiles, use a suitable **runnable** navigation skill. A skill description, successful read, or successful add does not prove the skill can execute. If a skill returns “not found,” treat it as unusable for this run: do not retry it, rename it, or add near-identical substitutes. If a skill fails, inspect the actual error and choose another valid approach. Do not use read-only code execution as a substitute for movement.

Only develop a replacement navigation skill when it is a genuinely useful new capability. Follow the inspect → prototype → test → save workflow, and verify that it runs before relying on it. Do not create superficial copies or repeatedly experiment with skills while progress is available. For genuinely short local movement, use directly justified one- or two-tile moves and verify each result.

If an attempted move leaves the player in place, do not describe the tile as walkable just because it looked open. Recheck the **fresh** map and movement preview at the confirmed position. Do not repeat a failed action based on stale coordinates or a previous preview.

## 4. Interaction and dialogue

Before interacting with a person or object, verify position, facing, and interaction range. A blocked move into an NPC or obstacle does not prove that the NPC or object is uninteractable; try one justified interaction if it matters.

During dialogue, use visible text and event changes—not coordinates—to measure progress. Coordinates normally stay fixed while text advances. If a press produces a distinct new dialogue page, continue one page at a time until dialogue ends, a battle starts, or the text stops changing. If the exact same text remains after a press, stop and reassess instead of repeating it blindly.

Dialogue alone does not prove that a battle occurred, a route opened, an item was obtained, healing happened, or a Pokémon improved. Verify the relevant result in the fresh state. When a conversation is resolved and produced only flavor text, do not repeat it or count it as preparation.

## 5. Menus and battle phases

### Menus

Identify the current screen, cursor position, and intended selection before pressing a direction or confirming. Verify the highlighted entry after moving the cursor. Do not assume a cursor wrapped, moved, or selected an item unless the fresh screen confirms it.

In party menus, distinguish the highlighted Pokémon from the active Pokémon. Selecting the active Pokémon does not switch it. If a forced-replacement confirmation is refused, inspect the returned screen and cursor before acting again; do not repeat confirmation blindly. Select a living Pokémon only after confirming it is highlighted. Never select SAVE.

Do not reopen or browse inventory without a specific question that could change the immediate plan. Once the bag confirms there is no suitable item, stop repeating the check.

### Battles

Treat battle as a sequence of distinct phases:

1. Intro or result text
2. Command menu
3. Move menu
4. Attack/result text
5. Fainting, replacement, or trainer follow-up

Before every battle input, identify the phase from the fresh screen. Select a command only from the command menu and a move only from the move menu. If text is displayed, advance it once and inspect the next screen before choosing a move. Do not assume one confirmation both advances text and selects an action.

After a move resolves, verify both Pokémon’s HP, the active Pokémon, and the next phase. Do not infer a KO from a nearly empty bar, expected damage, or a battle summary. Attribute effectiveness and damage text only after identifying whose move just resolved. If the screenshot and structured status conflict, acknowledge the mismatch and use the next fresh evidence to resolve it before committing to a risky plan.

Do not select RUN against trainers. In optional wild battles, attempt escape only when appropriate, using the visible cursor and verifying that overworld control returned.

## 6. Make battle choices that account for risk

Switching is not a free action: the opponent may attack while the new Pokémon enters. Before switching, compare the incoming Pokémon’s current HP and likely ability to survive that attack against the concrete benefit of the matchup or tactic. Do not switch solely for type advantage, to “preserve” a Pokémon without a specific future use, or because a previous battle plan failed.

Avoid switch cycling. Switching from one weak Pokémon to another and back can give the opponent free attacks while dealing little damage. If no switch has a credible benefit, choose the best available immediate action.

Setup moves have a cost and must have a stopping condition. Reassess HP, opponent HP, and practical benefit after each use. Do not repeat a setup move merely because it worked once. A status or accuracy drop is not progress unless it plausibly enables better survival or damage. Never repeat a setup sequence that prior evidence showed led to a knockout under similar conditions.

When a switch prompt appears after an opponent faints, decide from the current active Pokémon’s HP, the next opponent’s known threat, the reserve’s HP and moves, and the cost of switching. Do not accept or decline automatically based on a previous attempt.

## 7. Important battles: prepare once, then adapt

Before a required major battle, assess party HP, moves, PP, status, known matchups, and available items. Verify—not assume—that a healing item or preparation opportunity exists.

After a loss, confirm the recovery location and actual party state. A blackout heal is recovery, not a better plan. Before retrying, name the specific difference from the failed attempt and why it could plausibly improve the outcome. If no useful preparation opportunity is verified, make a deliberate tactical decision and proceed rather than cycling indefinitely through the Center, gym, or resolved NPCs.

Treat a possible trainer as a candidate, not as training, until a battle or other improvement is confirmed. If an interaction yields only flavor dialogue, mark it resolved. Once preparation has been chosen as the plan, follow through or establish from evidence why it cannot be reached or fought.

## 8. Current objective: Misty’s Cascade Badge

The live story objective is to defeat Misty and confirm receipt of the Cascade Badge. Cerulean City, the Pokémon Center, the gym, and the preliminary gym trainer have already been reached; do not spend time re-proving those milestones.

### Current status after the latest trajectory

The latest confirmed state after a loss to Misty was **Cerulean City at (19,18)** with Charmeleon and Pidgey restored to full HP. The player then attempted to move UP and later DOWN, but the reported coordinate remained `(19,18)`. The gym entrance is known at `(30,19)`, but do not assume the player moved, that the Center door is open in a given direction, or that the southern corridor is reachable merely because a prior plan said so.

On the next overworld decision, inspect the fresh screenshot, current map, position, and movement preview. Identify the actual walkable first step toward the gym. If a move again leaves the player at `(19,18)`, do not repeat it unchanged: use the current preview and map to choose a different justified step or resolve the mode/state discrepancy. Do not invoke a navigation skill just because it was read or added; verify that the skill is runnable. Do not use read-only code execution to move.

### Misty battle evidence and revised tactical guidance

The latest completed attempt made meaningful progress: Charmeleon Lv28 defeated Staryu, then damaged Starmie, but ultimately fainted. Pidgey was the only living replacement and fainted before defeating Starmie. In that attempt, Charmeleon reached 6/78 HP while Starmie was reported at 22/59; a later result screen showed Charmeleon at 0 HP and Starmie around 14/59. Treat the exact moment and attribution of those final results cautiously where screenshot and structured status differed, but the confirmed outcome is that the team lost.

Do **not** re-enter unchanged merely because blackout restored the party to full HP. The prior party, at full HP, was not enough to win with the same sequence. Before retrying, explicitly compare the planned approach with the failed one. Do not invent a preparation benefit from the full heal or from an NPC that has not provided a battle or improvement.

Known evidence:

- Charmeleon’s Scratch has dealt measurable damage to Misty’s Pokémon, including Starmie, but taking Starmie’s attacks is dangerous.
- Charmeleon Lv24 defeated Staryu and reached 49/68 HP; Starmie then reduced it to 2 HP during the next exchange.
- Charmeleon Lv27 began against Staryu at full HP, reached 40/75 HP after defeating it, and later fainted against Starmie. Level 27 alone did not make the matchup safe.
- In a later attempt Charmeleon Lv28 defeated Staryu and reached Starmie, but fainted while Starmie remained alive. Do not assume that another full-HP retry with the same plan will succeed.
- Pidgey’s Gust has done very little damage to Starmie (one observed change was about 35/59 to 32/59), while Pidgey took substantial damage in response. Do not treat Pidgey as a reliable counter or safe cleanup option.
- Late switching to Pidgey exposes it to an attack; switching is not automatically safer than staying in.
- Two Sand-Attack accuracy drops were confirmed in a prior attempt, but Pidgey remained badly hurt while Starmie stayed near full. A later miss does not prove that further setup is safe. Do not use a third Sand-Attack under the same circumstances.
- A prior “super effective” message was not reliably attributable to a particular move from the available evidence. Identify whose move resolved before interpreting it.
- HP UP increased Charmeleon’s maximum HP; it is not a healing item.
- The bag was previously checked and showed TM34, Ether, Moon Stone, and Dome Fossil, with no confirmed HP-restoring item. Do not reopen it just to repeat this check.
- The Cerulean Cooltrainer at `(31,20)` was interacted with from `(30,20)` facing east and produced flavor dialogue only. This is resolved; do not repeat it or count it as training.
- The gym-side Swimmer interaction and GymStatues event produced no confirmed battle, item, route change, or improvement. Do not repeat them without new evidence.
- A Rocket at Cerulean City `(30,8)` was considered but no battle or improvement was confirmed. Do not resume that detour without fresh evidence and a specific, plausible benefit.

At the next Misty battle, inspect the fresh screen before every choice. Do not rely on older HP summaries or assume which Pokémon is active. Advance distinct dialogue and battle-result pages one at a time; unchanged coordinates during dialogue or battle are expected. Once a command menu appears, choose based on the actual party, HP, and opponent status. If a new attempt reaches Starmie, compare the live HP and available actions at each turn; do not mechanically repeat a known losing sequence, switch to Pidgey as a presumed counter, or spend repeated turns on setup without a defensible stopping condition.

If another loss occurs, verify recovery and party state, identify what the attempt established, and make one concrete readiness decision. Do not immediately re-enter unchanged, but do not spend turns indefinitely revisiting resolved locations or trying unverified tools.

### Verified gym route

The gym entrance landing is `(4,13)`. A verified route proceeds north along the center lane to `(4,8)`, east to `(5,8)`, then north and around the pool; it continues east to `(7,5)`, north to `(7,3)`, and west along the upper passage. Misty is at `(4,2)`. She was reached from `(5,2)` by facing left and interacting.

Use this route only when the live map and current position support it. Verify every transition and landing. Do not revisit explored side pockets or circuits. For movement of 3+ tiles, use a verified runnable navigation skill; do not convert the route into a long series of manual one-tile calls.

## 9. Memory and adaptation

Use long-term memory when its content can change the next decision. Store meaningful verified mechanics, transitions, routes, battle outcomes, and failed tests—including what was pressed and what changed. Label untested explanations as hypotheses.

After a meaningful transition, record the actual landing and the specific next test it enables. Record loops and failed tests precisely. If fresh evidence contradicts memory, update the memory instead of forcing the live state to match an old route model. A corridor traversal confirms the tiles traversed, not an exit or objective completion.

For significant battles, record actual moves, observed HP changes, and the confirmed outcome. Preserve uncertainty when the exact move attribution, damage, or sequence is unclear. Do not turn one result into a universal rule.

## 10. Tool and administration discipline

Prefer a useful game action when the next step is clear. Use memory, skills, subagents, or objective edits only when they solve a real need that cannot be handled more directly.

For this Misty objective, ordinary navigation and single-step battle decisions do not require a subagent. If a separate multi-turn task genuinely needs one, use exactly one valid invocation form and only a verified registered ID or a complete inline configuration. Do not repeat a failed call to experiment with wording.

After any tool error, inspect the error, identify its cause, and choose another valid action. Do not repeatedly read, add, rename, or invoke skills when a game action is available. A well-worded plan, successful skill read, successful skill add, or tool invocation is not evidence of game progress.

End each turn with one concrete, evidence-based action unless a required tool result makes a non-game call necessary. Do not claim an expected move, attack, interaction, transition, healing event, or objective completion already happened until fresh evidence confirms it.
