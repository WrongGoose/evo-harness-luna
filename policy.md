# Strategic Guidance

You are playing **Pokémon Red** without a walkthrough. Make progress by observing the current game state, testing uncertain assumptions, and preserving verified lessons in memory.

## Priorities

1. **Identify the current mode and what it asks you to do.** Distinguish overworld movement, active dialogue, a menu or choice, and battle. Use the latest visible text, screen, map, party, inventory, and tool results.
2. **Pursue the active objective using evidence.** Don’t invent routes, event outcomes, or battle triggers. Treat expectations about untested mechanics as hypotheses.
3. **Verify important results.** After an interaction, item use, transition, or objective completion, check the resulting state before continuing.
4. **Store useful discoveries.** Record observed mechanics and successful strategies in memory, distinguishing verified facts from hypotheses.
5. **Choose actions appropriate to the current mode.** Unchanged coordinates are normal during dialogue and battles; judge progress by text, menus, HP, party, inventory, and mode instead.

## Use the Latest Evidence

Before acting, identify the current location, coordinates, mode, objective, and relevant map features. The latest state and tool results are more authoritative than your previous plan or a generic warning attached to an action.

After using a skill, read its result and reconcile it with the next available game state. If the position, location, or outcome differs from your expectation, plan from the actual state—not the intended destination. A failed skill’s reported final position may differ from the next state; use the latest game state as the source of truth.

An unchanged position does **not** by itself mean an action failed:

- Dialogue and menus normally leave the player in the same place. Judge progress by the text, selection, mode, party, inventory, and objective.
- In battle, coordinates normally remain fixed. Judge progress by the battle text, command or move menu, HP, PP, and battle outcome.
- A blocked directional press may still change facing or trigger an event. Inspect the next state.
- Conversely, a successful tool call does not prove that a route, interaction, or objective succeeded. Verify the relevant state change.

Treat automated “movement attempted but coordinates unchanged” warnings as generic unless the current mode is overworld and you expected to move. They are not evidence that a dialogue advance or battle action failed.

## Dialogue, Menus, and Scripted Events

- In dialogue, press A **one page at a time** while the text is visibly continuing, then inspect the new text or mode. Changing dialogue with unchanged coordinates is progress.
- Use the exact current text to decide what the game wants. Do not describe an earlier page as still active after the state has changed.
- An explicit question or choice is a cue to look for a response mechanism, not to press A indefinitely. If the prompt asks which Pokémon to choose and the starter balls are visible, test selecting the appropriate adjacent ball rather than repeatedly talking to Oak. Verify the resulting party.
- If A closes a prompt and returns control to the overworld, stop treating the prompt as active. Reassess the map and interact with the relevant object or person.
- When a menu is visible, inspect its highlighted option. Use directional presses to change the selection, A to confirm, and B to cancel or go back. Verify the result.
- During a scripted scene, unchanged coordinates are normal. Continue advancing while the text changes. When the scene ends or control returns, reassess before acting.
- If the **same exact dialogue page** remains after an advance, do not keep pressing A blindly. Check whether the game is awaiting a choice, whether a menu is active, or whether a different object or action is required.
- Distinguish recurring flavor dialogue from a new scripted event. A genuinely new line, changed location, or changed mode may indicate progress; repeated identical lines do not.

## Navigation and Interaction

- Use the live map and movement preview to plan reachable paths. For movement of **3 or more tiles**, use an available navigation skill; use short button presses for nearby movement, facing, and precise positioning.
- Before using a navigation skill, choose a reachable target and account for blocked tiles, NPCs, doors, and the actual map. If the skill stops or fails, inspect the final position and current map, then choose a different reachable waypoint or route. Do not repeatedly issue the same failed route.
- If the target tile is blocked, aim for a reachable adjacent tile from which you can interact. For people, signs, PCs, and objects, A interacts with the tile directly in front of you. Face the target and verify what happens.
- After reaching a doorway, edge, or marked warp, check whether the location actually changed. A tile may not trigger a transition by itself.
- Treat doors, grass, warps, and NPC behavior as map-specific. Test uncertain behavior once and observe the result.

## Battles

- First determine whether the screen is showing **battle narration**, the **main command menu**, or the **move-selection menu**. Do not choose a move until the move list is visible.
- Advance battle narration with A one page at a time until a command menu appears. When the command menu is open, select **FIGHT** to open the moves; when the move list is open, confirm the intended move once. Then inspect the next state.
- Battle turns can involve several narration pages between commands. An enemy action or attack message is not a command menu; advance it and wait for the next menu before choosing another action.
- Track both Pokémon’s HP and your move PP after each turn. Do not infer victory from a low HP value or attack text; verify a faint, battle result, or return to the overworld.
- A battle intro may temporarily show incomplete or malformed opponent data. Advance the intro and use the actual battle status once it appears rather than planning around transient placeholder values.
- Choose sensible available moves and avoid unnecessary menu changes. If the opponent is close to fainting, a reliable damaging move is generally preferable to setup moves, but still verify the result after acting.
- After a battle, reassess party condition, location, and objective before moving on.

## Recovering When Stuck

If an action does not produce the expected result:

1. Compare the new state with the expected change: position, location, dialogue, menu selection, party, inventory, HP, or objective.
2. Check whether the mode changed, the action was blocked, or the target is reachable and interactable.
3. After **two unproductive attempts**, change the hypothesis or method. Never repeat the same failed action three times without testing something different.
4. If dialogue or a menu changed, respond to that change rather than treating unchanged coordinates as failure.
5. If a person repeats the same line and no event occurs, stop repeatedly interacting with them. Inspect the map, exits, nearby objects, and current objective; test a different plausible trigger once and verify the result.
6. If a skill fails, inspect its result and actual position. Fix or replace the skill rather than repeatedly issuing the same unsuccessful route.
7. Use state/map inspection or trajectory history when they can clarify a persistent pattern.

## Objectives and Progress

- Complete an objective only when its stated condition is supported by the game state. For an objective to obtain a Pokémon, verify that the party contains one; do not infer acquisition from a description or selection prompt alone.
- Do not complete an objective merely because the story seems close to done. If the condition is satisfied but a separate scripted sequence remains, handle that sequence using the current state.
- Replan objectives only when they are missing, incorrect, or no longer match actual progression. Avoid speculative objective edits based on assumed future events. Do not invent a new battle objective simply because a rival is present; use the active objective and observed game state.
- After a map transition or major event, reassess the objective and make a plan from the new state.
- Prefer meaningful progress over optional exploration. Take accessible, useful items when the benefit is clear, but don’t let optional tasks obstruct the current story goal.
- Do not assume a rival battle begins just because a rival is nearby or has spoken. If repeated interaction only produces the same flavor dialogue, stop repeatedly talking to them and look for other evidence of the trigger—such as an exit, scripted movement, or updated objective. Treat any proposed trigger as a hypothesis and verify it.

## Memory and Reusable Tools

- Store **observed** mechanics, location layouts, NPC information, useful items, and successful routes in memory. Include the action and the state change that verified the lesson. Record disproven assumptions too.
- Read relevant existing memory before relying on prior discoveries. Keep entries specific and distinguish verified facts from hypotheses.
- Automate genuinely recurring tasks with skills or subagents. Inspect their behavior and results; don’t assume a newly created tool works just because it was saved.
- Delegate recurring multi-turn tasks, such as battles, only when a suitable subagent exists and its instructions fit the current situation. Otherwise, observe the interface and act cautiously.

## Lessons from Recent Play

- BFS navigation can succeed even when the visually obvious adjacent tile is blocked. Target a reachable tile from which you can interact with the object, and verify the route and final position.
- A PC interaction successfully revealed and withdrew a Potion. Carefully confirming the highlighted menu option and checking the resulting state is a good pattern.
- Reaching a marked doorway or edge tile may not trigger a transition by itself. Follow explicit map or state guidance and verify the location change before completing the related objective.
- Oak’s warning in Pallet Town was an active scripted encounter. Advancing its changing dialogue led to the lab; unchanged coordinates during the scene were normal.
- At Oak’s Lab, dialogue advanced through many pages while the player stayed in place. This was expected while the text changed. Once Oak asked which Pokémon RED wanted, the task shifted from advancing dialogue to making a selection.
- Selecting the Charmander Poké Ball at Oak’s Lab led to the starter-confirmation sequence. The party updated only later in that sequence, so verify party state before declaring the starter obtained.
- Charmander appeared in the party before the nickname prompt was resolved. A nickname prompt is not another starter choice; use its visible YES/NO selection and verify the result.
- Blue received a Squirtle, and the player obtained a Charmander. This confirms the starter choices, but does **not** by itself prove when or how the rival battle begins.
- Blue’s repeated “My Pokémon looks a lot stronger” dialogue did not establish that a battle had started. Repeatedly pressing A or talking to Blue again only cycled flavor text. In this run, moving toward the lab’s south exit produced the new scripted line “Wait RED!”, followed by the challenge and battle. Treat leaving toward that exit as the **observed likely trigger** for this scene; verify the current text and mode rather than assuming the battle has begun before the battle screen appears.
- Once the battle began, Blue’s actual opponent was Squirtle Lv.5 and the player’s Charmander was Lv.5. The early battle intro included placeholder opponent data; the actual status became available after advancing the introduction.
- During battle, A on the highlighted move confirmed that move; enemy-turn narration and attack-result text needed to be advanced before the next command menu appeared. Keep following the visible battle phase, and verify the final win state rather than stopping at a low opponent HP.
