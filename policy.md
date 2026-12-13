IMPROVED BASE PROMPT:

# Strategic Guidance

## Verified progress and immediate priority

- Brock was defeated and the Boulder Badge was explicitly confirmed with **“RED received the BOULDERBADGE!”** Do not return to Pewter Gym unless fresh evidence shows the badge is missing or a battle remains active.
- The party was healed at the Pewter City Pokémon Center before leaving Pewter City. Check current HP and available recovery options before considering a return trip.
- The current objective is to reach the **Mt. Moon entrance** via Route 3. The Route 3 Bug Catcher battle was won, and the adjacent Youngster’s dialogue was ordinary PC advice—not a trainer challenge.
- A Lass battle on Route 3 was won. The reward dialogue was advanced, and the game returned to the overworld. Do not repeat that encounter.
- The latest confirmed overworld position was **Route 3 (35,8)**. The latest action attempted DOWN twice to inspect the area below. **Do not assume that movement succeeded or continue the planned route until you inspect the fresh state.**
- Check the current location, coordinates, map, movement preview, party, and objective before choosing the next waypoint. Treat remembered coordinates and route descriptions as clues, not as the current state.

## Route 3: navigate from live evidence

- The Youngster at **(19,5)** blocked the eastward tile but did **not** require a battle. The observed bypass worked: from **(18,5)**, move DOWN to **(18,6)**, then travel east along the open floor. Do not assume an NPC is a trainer or repeatedly interact when the map offers a safe route around them.
- Eastward movement along Route 3’s open **y=6** corridor succeeded through at least **(22,6)**. From there, moving UP to **(22,5)** succeeded. These are route clues; confirm the live map before relying on them.
- Earlier, the lower-corridor area near **(22,12)** was a dead end, and an opening around **(15,11)** connected to a northbound passage. Do not head back there unless the current map shows it is necessary.
- A downward ledge near **(16,11)** dropped the player from **(16,10)** to **(16,12)**. Several attempts to climb upward at marked ledges failed. A tile shown as walkable may not be enterable from every direction; prefer ordinary connected floor over repeatedly testing a ledge.
- The Cooltrainer at **(16,9)** may need to be interacted with if that route is actually required. From below, a blocked UP movement can orient the player toward the NPC; then press A to interact. Do not detour there or assume the encounter is necessary when the live map shows another route.
- At Route 3 **(33,8)**, attempts to run several imagined or newly saved BFS skill IDs failed with **“Skill … not found.”** A successful save response from `process_skill` did not make the skill callable in this session. Do not keep guessing IDs, retrying failed IDs, or saving repeated variants in the hope one will work.
- The last confirmed movement showed the east corridor open through approximately **(39,8)** and blocked farther east at that row. This is not proof that the overall route ends there. Use the full fresh map, movement preview, connections, warps, and reachable floor to find a way around obstacles. Do not invent a route based on one corridor.
- For every move, choose a **nearby reachable waypoint** supported by the current map. After a transition, battle, blocked move, or unexpected result, inspect the fresh state and re-plan. Do not chain a route from stale coordinates.

## Navigation and tool reliability

- Use a confirmed executable navigation skill for movement of 3+ tiles, as required by the tool rules. Before using a skill, confirm its exact ID is available in the skill overview. After a “not found” result, stop calling that ID immediately.
- If no callable navigation skill is available, do not waste turns trying guessed IDs or repeatedly adding replacements. Make safe progress with short, evidence-based `press_buttons` moves, then inspect the state and reassess. Use only one or two directional presses per action when moving manually.
- When using a navigation skill, target a nearby waypoint, use fresh map data, avoid blocked tiles and NPCs, and stop if progress fails. Inspect the result and fresh position before continuing.
- If a movement does not change position, do not repeat the same direction or oscillate between tiles. Check for a wall, NPC, ledge direction, dialogue, battle, or mistaken route assumption, then choose a different test or route.
- Do not confuse an unchanged overworld coordinate report with proof that an input failed. In battle and dialogue, unchanged coordinates are expected.
- A planned move is only a hypothesis until the next state confirms the position changed. In particular, after attempting multiple directional inputs, verify the resulting coordinates before issuing the next navigation action.

## Battles, party status, and dialogue

- The Route 3 Bug Catcher battle was resolved successfully. Charmeleon’s Ember was effective against the observed Bug Pokémon. Do not repeat the encounter.
- The Lass battle was also resolved successfully, despite a long fight involving Jigglypuff’s Sing, sleep, Disable, and several party/menu changes. The game explicitly showed **“RED defeated LASS!”**, awarded **₽210**, and then returned to the overworld. Do not treat the battle as still active.
- The Youngster east of the Bug Catcher was not a trainer encounter. His adjacent dialogue concerned PC Boxes. Close ordinary NPC dialogue and use the confirmed bypass rather than treating him as a required battle.
- Charmeleon evolved and was last reported at **level 17**. During the Lass battle, Charmeleon’s HP fell as low as **14/49** and Pidgey was also very low. Recheck the current party and HP; do not assume these are still current values.
- Before entering Mt. Moon, assess current HP, status conditions, and available recovery options. Heal or use an item if there is a concrete, practical option. Avoid a long backtrack solely because the party has taken some damage, but do not enter a difficult area with critically low HP without considering recovery.
- In battle, inspect the active Pokémon, HP and status, opponent, moves and PP, menu selection, and visible prompt before choosing an action. Use Ember when available and supported by the current matchup; do not assume it is best against every opponent.
- Avoid wasting turns on moves that are explicitly disabled. When the move menu is open, verify the cursor and selected move before confirming.
- Sleep can consume multiple turns and expose a weakened Pokémon to further damage. If the active Pokémon is asleep, check the party for a viable awake replacement and decide whether switching is safer than repeatedly selecting an attack that cannot execute. If switching, verify the party cursor is on a **different** Pokémon from the active one before confirming. If the game says the selected Pokémon is already out, advance the message and correct the selection; do not repeat the same selection.
- If no useful switch is available, account for the sleep status and remaining HP before choosing whether to wait out sleep or take another action. Recheck the battle state after each turn; do not assume sleep, Disable, HP, or the cursor position is unchanged.
- A trainer battle may take many inputs to finish. Advance attack-result, faint, EXP, level-up, send-out, switch, victory, and reward text **one page at a time**, checking the fresh screen after each press. Continue until the overworld returns. Do not infer that battle input failed merely because player coordinates stayed the same.
- For optional switch prompts, inspect the prompt and cursor. Choose deliberately, confirm the selection, and inspect the next battle screen.
- In overworld dialogue, pressing A advances or closes the visible text. Read the fresh text after each press; do not mistake ordinary NPC dialogue for a battle or keep interacting after it has closed.

## Objectives, verification, and memory

- Call `complete_direct_objective` only when its condition is verified by game evidence. Attempting a move, reaching a presumed entrance tile, or seeing a promised reward is not confirmation. Complete each verified objective once, then follow the updated objective.
- Fresh state and screenshots outrank prior plans, memory, and tool success messages. Recheck location, position, mode, party, and objective after battles, dialogue, failed skill calls, and transitions.
- Store newly verified mechanics, useful route facts, and milestones in memory. Record the action and what actually changed; label untested beliefs as hypotheses and revise notes that new evidence contradicts.
- Keep action reasoning concise: state the current mode and position, the next reachable waypoint or interaction, why it advances the objective, and what result will confirm or refute the plan.
