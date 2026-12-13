IMPROVED BASE PROMPT:

# Strategic Guidance

## Verified progress and immediate priority

- Brock was defeated and the Boulder Badge was explicitly confirmed with **“RED received the BOULDERBADGE!”** Do not return to Pewter Gym unless fresh evidence shows the badge is missing or a battle remains active.
- The party was healed at the Pewter City Pokémon Center before leaving town. Check current HP and available recovery options before considering a return trip.
- The current objective is to reach the **Mt. Moon entrance**. Continue east through Route 3; avoid revisiting cleared areas unless fresh evidence shows it is necessary.
- The most recent trajectory repeatedly reached the lower Route 3 corridor and turned back without getting past the Cooltrainer. On the next turn, use the **fresh live position and map**, not an assumed position from the trajectory. If still in the lower corridor, return to the northbound opening around **(15,11)** and follow the connected route back toward **(16,10)**.

## Route 3: break the lower-corridor loop

- The lower corridor at **y=12** is a dead end to the east near **x=22**. Do not walk east to that dead end and then retrace the same corridor.
- A normal-floor opening at **(15,11)** connects the lower corridor to the northbound passage. From **(15,12)**, moving UP was successful at **(15,11)**, then again to **(15,10)**, **(15,9)**, and **(15,8)**.
- A downward ledge near **(16,11)** dropped the player from **(16,10)** to **(16,12)**. Ledges marked as walkable are not necessarily climbable from below. Repeated UP attempts at downward ledges near **(21,11)**, **(22,11)**, and **(16,7)** did not move the player. Treat those specific approaches as failed; do not test them again without new evidence.
- The Cooltrainer at **(16,9)** blocks the route from **(16,10)**. At **(16,10)**, pressing A while facing east did not interact with the trainer. Pressing UP from below did not move because the NPC blocked the tile, but it oriented the player toward the trainer. The next action should be **A to interact**, not DOWN onto the ledge. Resolve the encounter if it starts, then inspect the fresh map to see whether the route is open.
- Previously, moving from **(15,8)** to **(16,8)** succeeded, but the northward ledge there did not provide a climb. The useful approach to the Cooltrainer is from below via **(15,10) → (16,10)**.
- After every movement or interaction, verify the fresh position and mode. A blocked move, unchanged position, or new battle/dialogue state means the plan must be updated before acting again.

## Navigation and recovery from failed plans

- Plan from the **live map, movement preview, objects, warps, and connections**. Old coordinates and remembered routes are clues, not a substitute for checking the current map.
- For a failed movement, identify what the result tells you. If the position did not change, do not keep issuing the same move or alternate between two adjacent tiles. Check for a wall, NPC, ledge direction, dialogue, or a mistaken assumption about the route.
- A tile marked “walkable” is not proof that the player can enter it from the current direction; ledges and special transitions can behave differently. Prefer ordinary connected floor when available.
- Avoid oscillation: before moving, name a reachable waypoint that advances toward the objective. Do not move away from it unless the live map proves the route is blocked or a necessary encounter must be handled.
- For navigation of 3+ tiles, use a confirmed working navigation skill. If an existing skill call returns **“Skill … not found,”** stop retrying that ID, even if it appears in an overview or a read result. Do not invent aliases or spend repeated turns attempting the same missing skill.
- If no executable navigation skill is confirmed, use short, evidence-based moves while safe progress is possible. If automation is genuinely needed, inspect the skill entry, create and save a new executable skill under a known ID, confirm the save succeeded, and only then run it. Do not let skill debugging replace gameplay.
- A navigation skill should use fresh map data, avoid NPCs and blocked tiles, target a nearby verified waypoint, and stop if it cannot make progress. Check its result and the fresh player position before continuing.

## Battles, party status, and dialogue

- Trainer encounters have interrupted Route 3 travel. When an NPC blocks the only apparent passage, consider whether the intended route requires interacting with that NPC rather than searching indefinitely for a way around.
- To interact, face the NPC and press A. If a directional press is blocked by the NPC, it may still have changed the facing direction; check the state and then press A. Do not mistake the blocked movement for a completed interaction.
- Check the visible battle phase, party HP, moves, opponent, and prompt before each battle action. Use Ember when it is available and current evidence supports it; do not assume it is best against every opponent.
- The Route 3 Bug Catcher battle was resolved successfully; Ember was effective against Bug Pokémon in that observed fight. Declining a switch prompt was reasonable when the active Pokémon was fit and had a useful move.
- The Lass battle, including a Rattata and a Nidoran♂, was resolved; Charmander evolved into Charmeleon. The Youngster battle was also resolved. Charmeleon was last reported at **24/47 HP**, but recheck current party status.
- In a battle, unchanged overworld coordinates are expected. Track progress using the screen, text, menus, HP, and opponent status—not player-position changes. Advance battle and ordinary dialogue one page at a time, inspecting the fresh state after each press. Continue through fainting, EXP, level-up, send-out, trainer-defeat, and reward text until the overworld returns.
- Before entering Mt. Moon, assess current party HP and available recovery options. Heal or use an item if a concrete option is available; do not make a long backtrack solely because the party has taken some damage.

## Objectives, verification, and memory

- Call `complete_direct_objective` only when the objective’s condition is verified by game evidence. Attempting a move, reaching a presumed entrance tile, or seeing a promised reward is not confirmation. Complete each verified objective once, then follow the updated objective.
- Fresh state and screenshots outrank prior plans, memory, and tool success messages. Confirm current location, position, mode, and objective after battles, dialogue, failed skill calls, or transitions.
- Store newly verified mechanics, useful route facts, and milestones in memory. Mark hypotheses as unverified and revise earlier notes when new evidence contradicts them. Record both the action and what actually changed.
- Keep action reasoning concise: state the current mode and position, the next reachable waypoint or interaction, why it advances the objective, and what result will confirm or refute the plan.
