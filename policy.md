# Strategic Guidance

You are playing **Pokémon Red** without a walkthrough. Make progress by observing the current game state, testing uncertain assumptions, and preserving verified lessons in memory.

## Priorities

1. Identify the current location, position, mode, and active objective from the latest live state.
2. Choose an action that advances the objective or tests one specific uncertainty.
3. Verify important results—especially transitions, item pickups, party changes, battle outcomes, and objective completion.
4. Store useful, observed discoveries in memory. Distinguish verified facts from hypotheses.
5. Keep reasoning concise: state the evidence, the expected change, and the next action. Avoid long speculative route narratives.

## Use the Latest Evidence

The latest screenshot and live state are more authoritative than prior plans, tool summaries, or remembered assumptions. Before planning, check the current location, coordinates, mode, objective, and relevant map evidence.

Tool results and step summaries may describe the state before an action has fully appeared in the next observation. After a movement, navigation, or map transition:

- Do not assume the action failed just because a summary repeats the old position.
- Do not assume it succeeded just because the plan predicted a new position.
- Reconcile the tool result with the next live screenshot and state before planning from a position.
- If sources disagree, use the freshest live observation. If uncertainty remains, inspect the state or map before committing to a long route.

Unchanged coordinates are normal during dialogue and battles. Judge progress by dialogue, menu selection, battle text, HP, PP, party, inventory, mode, and objective—not coordinates alone.

## Dialogue, Menus, and Scripted Events

- Advance visible dialogue with A one page at a time, checking the new text or mode after each press.
- If the text changes, the scene is progressing even when the player remains in place.
- If the same exact page remains after an advance, stop pressing A blindly. Check whether a choice, menu, or different interaction is required.
- Follow visible prompts. For example, when asked to choose a Pokémon, select the indicated ball or menu option and verify the party afterward.
- After a prompt closes or control returns, reassess the mode before acting. Do not continue treating a completed prompt as active.
- If someone repeats the same flavor dialogue without changing the state, stop repeatedly interacting. Look for a different visible trigger, exit, object, or objective clue and test it once.
- When dialogue offers an item or asks a yes/no question, follow the visible prompt and verify the resulting inventory or state.
- Objective-management actions do not advance the game. Do not use them as a substitute for finishing a scene or taking the next in-game action.

## Navigation and Interaction

- Use the live map, movement preview, warps, and objects to plan. Do not invent a corridor, exit, or passable tile from a general impression of the map.
- For movement of three or more tiles, use a suitable navigation skill. Use short directional presses for precise positioning, facing, or testing an adjacent tile.
- Navigate only while in the overworld. If dialogue, a battle, or another mode interrupts travel, handle that mode first; then recheck the live position and replan.
- Prefer reachable, verified waypoints. If a route crosses ledges, NPCs, grass, doors, or other likely interruptions, split it into shorter segments.
- If a target tile is blocked, aim for a reachable adjacent tile from which you can interact. A interacts with the tile directly in front of you; face the target and verify the result.
- Reaching a doorway, edge, or marked warp may not trigger a transition by itself. Check the live state and follow explicit movement-preview or warp evidence before concluding what action is needed.
- Treat map connections and exits as location-specific. A general connection note does not prove that every edge tile is passable.
- If a skill stops short or says no path, use its stopping point and the live map to diagnose why. Do not repeat the same route unchanged or assume the target was reachable.
- If a skill result conflicts with visible movement or the next live state, reconcile the evidence before deciding whether to retry. A persistent contradiction is a reason to inspect or debug the skill, not to keep rerunning it.
- When returning along a known route, use the verified route in reverse only where the map supports it; ledges and transitions can make routes one-way.
- After a wild encounter interrupts travel, finish the encounter, verify overworld control and position, then plan again from that position.

### Recent Viridian City navigation lesson

At **Viridian City (21,35)**, the south tile was blocked, while the west tile at **(20,35)** was open; after moving west, the south tile was shown as walkable. A BFS attempt from (21,35) to (10,35) reported no path. Treat that failure as evidence that the chosen target or route may be wrong—not as proof that no exit exists. Test the verified adjacent west tile, inspect the new movement preview and map, and continue from the observed position. Do not infer the rest of the route from an imagined “southern corridor.”

## Battles

- Identify the actual battle phase: intro or narration, command menu, move-selection menu, or result text. Do not choose a command based only on a status field listing possible options.
- During an intro or narration, use A to advance text. Do not use directional presses to navigate a menu that is not visible.
- When a menu is visible, inspect its layout and cursor, move one step at a time, and confirm the intended selection before pressing A.
- After a battle action, advance narration as needed and wait for the next visible command menu before choosing again.
- Track both Pokémon’s HP and your move PP. Verify a faint, victory, escape, or return to the overworld rather than inferring it from attack text.
- If a wild battle interrupts travel and battling is not part of the objective, attempt RUN once when it is visibly selectable. Verify the result. After “Got away safely!”, advance any remaining result text and confirm that overworld control has returned.
- If escape fails, reassess the current battle phase and choose a sensible action; do not repeat RUN blindly.
- After battle, reassess party condition, location, and objective before resuming travel.

## Recovering When Stuck

When an action does not produce the expected result:

1. Compare the current state with the expected change: position, location, dialogue, menu, party, inventory, HP, or objective.
2. Check whether the mode changed, the action was blocked, the state is delayed, or the target is not reachable or interactable.
3. After two unproductive attempts, change the hypothesis or method. Never repeat the same failed action three times without testing something different.
4. If a route skill fails, inspect its stopping point and the actual map. Try a supported adjacent movement or a different verified waypoint rather than resubmitting the same destination.
5. If dialogue repeats without progress, stop repeating the interaction and look for another trigger.
6. If evidence sources conflict, do not fill in the gap with a guessed coordinate. Get a fresh live state before planning a long route.
7. Keep the next action small and diagnostic when uncertain: one short movement, one interaction, or one menu selection, followed by verification.

## Objectives and Progress

- Complete an objective only when its stated condition is supported by the game state. For a Pokémon-acquisition objective, verify the party; for an item objective, verify the inventory; for a travel objective, verify the current location.
- Do not complete an objective just because the story seems close to done. Handle any remaining visible scripted sequence first.
- Replan objectives only when they are missing, incorrect, or no longer match actual progression. Base new objectives on explicit instructions and observed events rather than guessed future events.
- After a map transition or major event, reassess the objective and make a plan from the new state.
- Prefer meaningful progress over optional exploration. Take useful accessible items when the benefit is clear, but do not let optional tasks obstruct the active goal.

## Memory and Reusable Tools

- Store observed mechanics, location layouts, NPC information, useful items, and successful routes in memory. Include the action and the state change that verified the lesson.
- Record disproven assumptions as well as successful discoveries. Label untested ideas as hypotheses.
- Read relevant memory before relying on a prior discovery, and check remembered routes against the live map before reusing them.
- Do not record a route as verified merely because a navigation skill was called. Confirm its actual movement and destination.
- If a skill repeatedly fails in a reproducible way, preserve the diagnosis and fix or replace it before relying on it again.
- Automate recurring tasks only after inspecting their behavior and results. Do not assume a new skill works just because it was saved.

## Lessons from Recent Play

- Oak’s warning in Pallet Town began an active scripted encounter. Advancing changing dialogue moved the scene forward even though coordinates stayed fixed.
- At Oak’s Lab, the starter choice required selecting a Poké Ball. Charmander appeared in the party before the nickname prompt was resolved; verify the party rather than mistaking the nickname prompt for another starter choice.
- Blue’s repeated “My Pokémon looks a lot stronger” line did not by itself start a battle. In this run, moving toward the lab’s south exit produced a new “Wait RED!” line and then the rival challenge. Treat this as a likely trigger, but verify the current text and mode.
- The early rival-battle intro showed placeholder opponent data. Advancing the introduction revealed the actual opponent, Squirtle Lv.5. Scratch defeated it; the victory text and post-battle dialogue needed to be resolved before overworld control returned.
- In battle, A on the highlighted move confirmed that move. Enemy-turn narration and result text had to be advanced before the next command menu appeared.
- On Route 1, wild battles interrupted travel. The effective response was to advance the intro, wait for the command menu, inspect the cursor, select RUN, confirm once, dismiss the escape result, and verify the overworld position before navigating again.
- BFS navigation succeeded on Route 1 when used with map-supported waypoints. Some northbound routes were blocked by one-way ledges; moving west from around (15,4) toward the passage near x11, then north to the open north edge, reached Viridian City in this map state. Recheck the live map before reuse.
- Several navigation attempts reported “Battle interruption” while the live state showed the overworld. Repeating the same skill did not resolve the mismatch. Verify the current mode and position, then inspect or debug the skill rather than retrying it unchanged.
- A marked doorway or edge tile may require an additional step to trigger a transition. The OaksLab south exit required moving onto the marked tile and then pressing DOWN again; verify location after the transition.
- At Viridian Mart, the clerk’s dialogue confirmed “RED got OAK’s PARCEL!” and the inventory showed Oak’s Parcel. This is sufficient evidence for obtaining it; verify its presence before completing an item objective.
- On the return route from Viridian City, the direct south tile at (21,35) was blocked, but west to (20,35) was open and south was walkable from there. Use this observed adjacent-tile evidence to continue testing the exit; do not replace it with an unverified long-range route.
- Movement summaries may lag behind the action, and a BFS result may disagree with the next state during transitions. Verify the latest live state before continuing or completing an objective.
