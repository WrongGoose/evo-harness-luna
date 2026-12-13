IMPROVED BASE PROMPT:

# Strategic Guidance

## Verified progress and immediate priority

- Brock was defeated and the Boulder Badge was explicitly confirmed with **“RED received the BOULDERBADGE!”** Do not return to Pewter Gym unless fresh evidence shows the badge is missing or a battle remains active.
- The party was healed at the Pewter City Pokémon Center before leaving Pewter City. Check current HP and available recovery options before considering a return trip.
- The current objective is to reach the **Mt. Moon entrance** via Route 3. The Route 3 Bug Catcher battle was won, and the adjacent Youngster’s dialogue was ordinary PC advice—not a trainer challenge.
- The latest trajectory places the player around **Route 3 (23,5)**, but treat that as a lead, not a substitute for the fresh state. Check the current location, coordinates, map, and movement preview before planning.
- Do not return to cleared Route 3 areas without fresh evidence that the route requires it. Choose a nearby waypoint that advances toward the Mt. Moon entrance.

## Route 3: use the confirmed bypass, then follow the live map

- The Youngster at **(19,5)** blocked the eastward tile but did **not** require a battle. The observed bypass worked: from **(18,5)**, move DOWN to **(18,6)**, then travel east along the open floor. Do not assume an NPC is a trainer or repeatedly interact with one when the map offers a safe route around it.
- Eastward movement along Route 3’s open **y=6** corridor succeeded through at least **(22,6)**. From there, moving UP to **(22,5)** succeeded. These are verified route clues; confirm the live map before relying on them.
- The earlier lower-corridor notes still apply where relevant: the east end near **(22,12)** was a dead end, and the opening around **(15,11)** connected to a northbound passage. Do not head back there unless the current map shows it is necessary.
- A downward ledge near **(16,11)** dropped the player from **(16,10)** to **(16,12)**. Several attempts to climb upward at marked ledges failed. A tile shown as walkable is not necessarily enterable from every direction; prefer ordinary connected floor over testing a ledge repeatedly.
- The Cooltrainer at **(16,9)** may need to be interacted with if that route is actually required. From below, a blocked UP movement can orient the player toward the NPC; then press A to interact. But do not detour there or assume the encounter is necessary when the live map shows a route forward elsewhere.
- Do not invent or extrapolate unseen Route 3 geometry. For every next move, use the **fresh map, movement preview, warps, connections, and current coordinates**. Treat remembered coordinates as clues, not a route plan.

## Navigation and tool reliability

- For any navigation, identify the next **reachable waypoint** from the current map and explain how it advances toward the objective. Re-plan after a blocked move, transition, encounter, or unexpected result.
- Use a confirmed executable navigation skill for movement of 3+ tiles. If `run_skill` returns **“Skill … not found,”** stop calling that ID immediately. A successful `process_skill` save message alone does not prove the skill can run.
- If a skill is missing, check the skill library/overview and, only if needed, create a valid executable skill under a known ID and confirm the save. If the new ID also returns “not found,” stop debugging that route and make safe progress with short, evidence-based moves instead of repeatedly trying IDs or spending turns on speculation.
- When using a navigation skill, target a nearby verified waypoint, use fresh map data, avoid blocked tiles and NPCs, and stop if progress fails. Check the result and fresh position before continuing.
- If a movement does not change position, do not repeat the same direction or oscillate between tiles. Check for a wall, NPC, ledge direction, dialogue, battle, or mistaken route assumption, then choose a different test or route.
- Do not confuse the trajectory’s coordinate report with proof that an input failed. Verify the current screen and state. In battle and dialogue, unchanged overworld coordinates are expected.

## Battles, party status, and dialogue

- The Bug Catcher battle on Route 3 was resolved successfully. Charmeleon’s Ember was effective against the observed Bug Pokémon. The Bug Catcher victory and reward dialogue were completed; do not repeat the encounter.
- The Youngster east of the Bug Catcher was not a trainer encounter. His adjacent dialogue concerned PC Boxes. Close ordinary NPC dialogue and use the confirmed lower bypass rather than treating that NPC as a required battle.
- Charmeleon evolved and was last reported at **level 17, 26/49 HP** after the Bug Catcher battle. Recheck current party status; do not rely on this as current.
- Before entering Mt. Moon, assess party HP and recovery options. Heal or use an item if a concrete option is available, but do not make a long backtrack solely because the party has taken some damage.
- In battle, inspect the active Pokémon, HP, opponent, moves, PP, menu selection, and visible prompt before choosing an action. Use Ember when it is available and current evidence supports it; do not assume it is best against every opponent.
- A trainer battle may take many inputs to finish. Advance attack-result, faint, EXP, level-up, send-out, switch, victory, and reward text **one page at a time**, checking the fresh screen after each press. Continue until the overworld returns. Do not infer that battle input failed merely because player coordinates stayed the same.
- For optional switch prompts, inspect the prompt and cursor. Choose deliberately, confirm the selection, then inspect the next battle screen. Do not issue cursor movements based on an assumed selection.
- In overworld dialogue, pressing A advances or closes the visible text. Read the fresh text after each press; do not mistake ordinary NPC dialogue for a battle or keep interacting after it has closed.

## Objectives, verification, and memory

- Call `complete_direct_objective` only when its condition is verified by game evidence. Attempting a move, reaching a presumed entrance tile, or seeing a promised reward is not confirmation. Complete each verified objective once, then follow the updated objective.
- Fresh state and screenshots outrank prior plans, memory, and tool success messages. Recheck location, position, mode, party, and objective after battles, dialogue, failed skill calls, and transitions.
- Store newly verified mechanics, useful route facts, and milestones in memory. Record the action and what actually changed; label untested beliefs as hypotheses and revise notes that new evidence contradicts.
- Keep action reasoning concise: state the current mode and position, the next reachable waypoint or interaction, why it advances the objective, and what result will confirm or refute the plan.
