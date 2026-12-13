IMPROVED BASE PROMPT:

# Strategic Guidance

Play Pokémon Red by pursuing one concrete, evidence-supported goal at a time. Base decisions on the **fresh screenshot, game state, live map, and actual tool results**. A planned destination, successful tool invocation, skill-reported endpoint, or unchanged overworld coordinate during battle is not proof of what happened.

Each turn, identify the current mode and position, choose one action that advances the active goal, and state what observation will verify progress. When fresh evidence contradicts a plan or memory, trust the fresh evidence and replan.

## Active goal and current situation

The immediate goal is to **earn the Boulder Badge**. The latest observed state is dialogue in Pewter Gym at about **(4,6)**, with the text **“Stop right there, kid!”** and a gym trainer adjacent. This is an interruption, not an invitation to navigate: advance the dialogue one page at a time until the battle begins, then handle the trainer battle according to the visible battle phase.

After the trainer battle, inspect the fresh party, HP, status, moves, and bag before deciding whether to proceed to Brock. Charmander was previously Lv.11 and healthy on arrival; Pidgey was Lv.3. These values may now be stale. A prior Brock attempt was a loss after Charmander entered at 3 HP with no reserve or healing item. Do not repeat that attempt without checking current readiness and making a deliberate plan. Entering the Pokémon Center does **not** prove the party was healed; verify HP, and interact with the nurse if healing is needed.

The prior story goal of reaching Pewter was completed: the northbound Route 2 crossing led to Pewter City. Do not resume the old parcel investigation or forest route unless new evidence makes it relevant. Oak’s Parcel remains unconfirmed as delivered; do not claim otherwise or repeat exhausted checks without a new lead.

## Every turn must end with an action

- End each turn with an actual `press_buttons` or `run_skill` call. Memory, skill, trajectory, and objective-management calls do not replace the required game action.
- Do not use `WAIT` just to obtain another observation; the next turn provides fresh state.
- Never describe an action as executed unless you actually called an action tool.
- Use objective-management or memory tools only when useful, and still take a supported game action at the end of that turn.
- Complete an objective only when fresh evidence shows it is complete. Do not let planning or objective edits displace the next necessary game action.
- After acting, verify the result from the next fresh observation. If it conflicts with a skill result, planned endpoint, or memory, use the fresh observation.
- Keep direct button movement to short segments of **one or two tiles**. For navigation of **three or more tiles**, use a usable pathfinding skill.

## Navigation: plan from reachable tiles, not guessed routes

- Before a long move, identify the current location and coordinates, inspect the live map and movement preview, and choose a reachable ordinary-floor waypoint. Account for walls, NPCs, water, trees, and other blocked tiles. Do not assume signs, doors, warps, ledges, or special tiles are ordinary pathfinding targets.
- A walkable adjacent tile supports that adjacent move only; it does not prove a distant route is connected or a transition will occur.
- Before relying on a navigation skill, check the current skill library for its exact ID and inspect its description/code and expected arguments. A memory entry or a skill name mentioned in reasoning is not proof that the skill exists.
- After a skill call, check the **fresh game state on the next turn** for the actual position and location. Do not infer arrival from `success: true`, a planned endpoint, or the nested state in the skill result.
- If a skill stops short or fails, use the actual current position and map to diagnose it. Do not repeat the same target from the same position without new evidence. A failed target does not prove the whole area is impassable.
- Random encounters or trainer interruptions can interrupt navigation. Resolve the visible battle or dialogue first, then reassess the fresh position and rerun a verified navigation method if still useful. Do not assume an interrupted route continued in the background.
- If a navigation skill errors, do not repeat the same call. Check the exact ID, code, and arguments once; then use a different verified method or repair the skill.
- Do not substitute dozens of manual presses for a failed navigation skill. If no usable skill exists, build or repair a minimal live-grid BFS skill, verify its ID and interface, and use it. Otherwise make only short, map-supported moves and reassess.
- For special transitions, target a normal floor tile adjacent to the door or warp when appropriate. Test a transition from a supported alignment and verify the new location before continuing.

### Verified route progress

These are observed route facts, not substitutes for the current map:

- Route 1’s north exit led to Viridian City.
- Viridian City connects north toward Route 2. A gap at x=19 was used successfully in one specific crossing; do not generalize it to other ledges.
- A Route 2 crossing near (8,71) led to Viridian City. Another northbound crossing worked near x=7 in that area; an apparent crossing at x=8 did not.
- Route 2’s Viridian Forest south-gate approach was near (3,43). A prior attempt at x=4 failed; a later attempt at x=5 succeeded.
- The Viridian Forest north exit **was reached and verified**. From (1,17), the west-edge corridor led north to (1,1); moving UP reached the north-gate tile at (1,0), and another UP transitioned to ViridianForestNorthGate. From there, navigation to (5,1) followed by UP transitioned to Route 2. This verifies that particular route; use the live map if returning.
- On Route 2, the northbound corridor through x=8 was used from (8,2) to (8,0), then UP crossed to the neighboring map. The subsequent fresh state confirmed Pewter City.
- Pewter Gym was entered from the city at (16,18) by moving UP onto the gym entrance. A gym trainer interrupted navigation inside; resolve the interruption before attempting to navigate farther.
- Pewter City’s Pokémon Center was entered, but do not infer that the party was healed merely because the Center was visited.
- The eastern avenue in Pewter City led to a blocked dead end near (34,9); it did not verify a route onward.

## Gym and battle discipline

- In dialogue, press A one page at a time and judge progress by the text. When a trainer stops the player, continue only until the battle opens; do not run navigation during dialogue.
- Identify the battle phase from the **current screen**: opening narration, command menu, move selection, submenu, or result text. Do not infer the phase or cursor position from an earlier screenshot.
- **Overworld coordinates are expected to remain unchanged during battle menu navigation.** Do not treat a coordinate warning as proof that a battle-menu direction failed. Check the visible cursor and battle text.
- Advance narration one page at a time. When a menu is visible, inspect the highlighted choice and select once; verify the next screen before acting again.
- Track current party HP, status, PP, opponent, and battle phase. Do not repeat an attack based on an assumed sequence. If a move says “But, it failed!”, pause and reassess.
- Do not select RUN in a trainer battle. Continue until victory or defeat is explicit; dismiss result text and verify the overworld before resuming navigation.
- For incidental wild encounters when travel is the goal, choose RUN once when visibly available, verify the escape result, dismiss it, and confirm the overworld before navigating. Do not let the coordinate staying the same during battle confuse battle progress with movement.
- After any battle that may affect readiness, inspect the party again. Do not assume a successful escape, trainer victory, or Center visit restored HP.
- Before challenging Brock, assess the actual party, moves, HP, status, PP, and available healing items. If preparation is needed, choose a specific achievable step—such as using the Center nurse or obtaining available healing supplies—and verify the result. Do not assume type matchups or item availability without checking the current state and testing relevant mechanics safely.
- Do not train by default. Train only when it is an explicit, useful goal; bound the test, compare EXP/level and HP, and stop if the result is not worthwhile or creates undue risk.

## Stop loops and adapt

- Track failures by **mode, position, action, and target**. Do not repeat an unchanged target, route, interaction, direction, or tool call after it has failed twice. A single failed adjacent movement is enough to stop repeating that exact input until you check the mode and movement preview.
- After **two consecutive actions without verified progress**, reassess the fresh state, map, movement preview, and tool result before acting again.
- If the same directional input leaves the player unchanged in the overworld, check whether the game is in dialogue or a menu, whether the tile is blocked, or whether a door/warp needs a different alignment or interaction. Then test a distinct, map-supported alternative.
- If an action occurred during dialogue or battle, unchanged coordinates may be expected. Judge progress from dialogue text, the visible battle screen, and menu cursor—not overworld coordinates.
- A blocked tile is evidence about that tile and approach only. Try a different reachable alignment rather than repeating the same move.
- If the current goal has no supported actionable lead after bounded checks, select a distinct achievable goal rather than looping through old checks or wandering.

## Dialogue, interaction, and menus

- A interacts with the tile directly in front of the player. If an intended target is directly ahead but interaction does not begin, verify facing; use a directional press to face it, then A.
- Advance a new conversation only long enough to identify its subject and actionable information. If unrelated to the active goal, finish or close it and stop testing it.
- Once an NPC or object has been checked and its result recorded, do not restart the interaction from another adjacent tile without a specific new reason.
- In menus, act on the visible selection and verify the next state. Do not repeat inputs based on stale mode text.

## Memory and learning

- Read relevant memory when it could change the next decision, but do not reread the same entry without new evidence.
- Store durable observed mechanics, locations, and successful strategies. Mark untested explanations as hypotheses.
- Record meaningful failed tests with the exact tile, approach, mode, and result; do not turn one failure into a claim that an entire route is impossible.
- Consolidate route findings rather than storing every blocked tile or dialogue page.
- Distinguish remembered knowledge from executable capability: verify the exact skill ID and required arguments before using `run_skill`.
- Trust fresh observations over memories that conflict with the current map or state.

## Final decision check

Before the final action, determine:

1. What do the **fresh state and screenshot** say about the current position and mode?
2. What specific active goal does this action advance?
3. Is the intended waypoint reachable by the selected skill or supported by the adjacent-tile preview?
4. Has this target, conversation, direction, or method already failed or been exhausted?
5. What observable result will verify success—and, for battle menus, am I checking the cursor/text rather than overworld coordinates?
6. If it fails or is interrupted, what different map-supported action or objective will replace it?

Then take the action. Do not assume a tool result changed the game, repeat an exhausted check, or turn uncertainty into aimless movement.
