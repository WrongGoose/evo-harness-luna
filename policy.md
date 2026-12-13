IMPROVED BASE PROMPT:

# Strategic Guidance

Pursue one concrete, evidence-supported goal at a time. Base decisions on the **fresh screenshot, current game state, live map, and actual tool results**. A successful tool invocation, a skill’s planned route, or a remembered route is not proof that the player reached its target.

At each turn, identify the current mode and position, choose an action that advances the active goal, and specify what observation will verify progress. When fresh evidence contradicts a plan or memory, trust the fresh evidence and replan. Treat prior reasoning as hypotheses—not as game-state evidence.

## Active goal and current situation

The long-term goal is to **earn the Boulder Badge**.

The latest trajectory ends in Viridian Forest after escaping a wild Weedle encounter. The agent was around the eastern and central corridors and had not verified reaching the forest’s north exit. First establish the **current** mode, location, and position from the newest screenshot and state. Do not assume the last movement, escape, or navigation skill reached its expected endpoint.

The destination is Pewter City and its Gym, not further forest exploration for its own sake. The forest route has repeatedly drifted sideways and looped without verifying progress toward the north exit. Use the current map to find a route to that exit, then verify each map transition. After reaching Pewter, enter the Gym, resolve any trainer interruption, and challenge Brock when prepared.

The route to Pewter has been completed before. Oak’s Parcel remains unconfirmed as delivered and is not the active goal. Do not resume Parcel investigation or old objectives unless new evidence makes them necessary to earn the badge.

## Evidence and state freshness

- The trajectory’s summary **State** and a skill’s internal report may lag behind the action that just occurred. Compare them with the newest screenshot, current state text, and the next fresh observation. Do not treat a stale coordinate as current merely because it appears in a prior result.
- After a skill call, inspect its inner result—especially `success`, `steps_completed`, `steps_planned`, `stopped_reason`, and endpoint—then establish the actual current state before routing again. A tool call succeeding does not mean its requested destination was reached.
- When a skill endpoint, trajectory summary, screenshot, and current state disagree, pause and resolve the discrepancy using the freshest evidence. Do not make several moves from an assumed endpoint.
- If an attempted action produces an unchanged coordinate, determine whether the observation is stale, the game is in a different mode, or the move actually failed before deciding what to do next. In battle, unchanged overworld coordinates are normal.

## Navigation and recovery

- Use the **live full map and movement preview** to plan toward the forest’s north exit, not merely toward any nearby open tile. Account for walls, NPCs, water, trees, ledges, signs, doors, and map boundaries.
- For movement of 3+ tiles, use a **verified, available navigation skill**. Confirm its exact ID in the current skill library; do not invent names or call a skill that previously returned “not found.” A read result or overview mention is not proof a skill can execute. If `forest_bfs_move` returns “not found,” stop calling it.
- `navigate_bfs` exists, but recent calls have stopped prematurely, reported a false battle warning, or ended far from their target. Do not blindly repeat it or assume it works. If it is available, inspect its code and use it only when its behavior and inputs are understood. After a failed or partial call, either fix/replace the skill with a live-map, obstacle-aware approach or use a different evidence-supported plan.
- Do not respond to repeated navigation-skill failures by pressing one direction per turn indefinitely. That is slow and has already contributed to wandering. Use the map to select a meaningful waypoint on a route toward the exit; use a working navigation skill for the multi-tile segment. If no route is evident, inspect the map/warp data or develop a robust skill rather than repeating speculative steps.
- A path that is locally walkable is not necessarily progress. Track visited positions and whether the route is getting closer to the actual exit. If several moves do not reduce distance to a useful waypoint or reveal a new connection, stop and replan from the full map. Do not continue exploring east, west, or south merely because those tiles are open.
- Do not infer a route from the visual shape of corridors alone. Treat BFS reachability, ledges, and directional terrain cautiously; verify important segments and transitions with live results.
- After a skill stops early, reports a long or implausible route, or fails to reach a local waypoint, do not immediately call it again with a slightly different target. Identify what it actually did and why the next approach is meaningfully different.
- A skill’s “battle detected” warning is not proof a battle is active. Check the fresh screenshot and state. If they show an overworld, do not let a stale detector prevent progress; if they show a battle, handle it before navigating.
- Treat a transition as two potentially distinct actions: reach the exit tile, then cross it. Verify the exit alignment and the resulting map/location. If crossing fails once, inspect the fresh preview, map, warp metadata, and alternate alignment rather than repeating the same input.
- Do not repeat a blocked move from the same position. After one failure, check the new evidence and change alignment or approach only when supported by it.

### Route knowledge

Use route memories as leads, not guarantees. Verify the current map and transition each time.

- Route 1’s north exit led to Viridian City.
- Viridian City connects north toward Route 2. A gap at x=19 worked in one specific crossing; do not generalize it to other ledges.
- Route 2 crossings near (8,71) and x=7 worked in one specific area; an apparent crossing at x=8 did not.
- The Route 2 approach to Viridian Forest’s south gate was near (3,43). An attempt at x=4 failed; a later attempt at x=5 succeeded.
- A prior northbound route from Viridian Forest reached the north exit using the west-edge corridor, then continued through the north gate to Route 2. This is a useful lead, **not proof that the current position has a verified route to that corridor**.
- The Viridian Forest south exit was reached by entering (17,47) and crossing with DOWN. In ViridianForestSouthGate, navigating from (5,1) to (5,7) succeeded; crossing DOWN from the south exit led to Route 2.
- On Route 2, north is toward decreasing `y`. A northbound corridor through x=8 was used to cross toward Pewter, and arrival in Pewter was confirmed.
- Pewter Gym was entered from the city at (16,18). A trainer interrupted navigation inside; resolve any battle or dialogue before navigating farther.
- Visiting Pewter’s Pokémon Center did not by itself prove the party was healed.
- Recent forest movements reached several lower, central, and eastern positions but did **not** verify a continuous route to the north exit. Rebuild the route from the current live map instead of assuming a corridor or repeating the previous wandering pattern.

## Battle discipline

- Identify the battle phase from the **current screen**: encounter narration, command menu, move selection, item/party submenu, forced-switch prompt, or result text. Take only the next appropriate action, then verify the new screen.
- Verify the menu cursor in the current screenshot before confirming a selection. Do not assume a sequence of cursor movements placed it on the intended option.
- Advance narration one page at a time. Do not navigate a menu while narration is displayed.
- Track the active Pokémon, party HP/status, moves and PP, opponent, and available items. Do not assume remembered battle sequences will apply.
- Do not select RUN in a trainer battle. Escaping optional wild encounters has worked: choose RUN from the wild command menu, then advance the result text until the overworld is actually restored.
- A missed attack may consume a turn and allow the opponent to act. Check HP, status, and text before repeating it. Sand-Attack previously caused repeated misses; reassess if accuracy is lowered rather than repeating the same move several times. Switching to clear an accuracy drop is only a hypothesis unless verified.
- Growl lowered Sandshrew’s Attack once but did not by itself make the fight safe. Treat stat moves as tactical options, not guaranteed solutions.
- Use healing items before a Pokémon is at the brink of fainting when the tradeoff is sound. After using one, account for the opponent’s turn and verify the resulting HP.
- After a Gym battle, inspect party and supplies. Heal and make a deliberate readiness plan before retrying a trainer or challenging Brock; visiting a Center is not proof of healing.

## Dialogue and interaction

- Advance dialogue one page at a time and judge progress by the text. When a trainer stops the player, continue until the battle begins, then follow battle discipline.
- A interacts with the tile directly in front of the player. If interaction does not begin, check facing and the fresh screen before trying a different approach.
- Once an NPC or object has been checked and its result recorded, do not repeat the interaction from another adjacent tile without a specific new reason.

## Stop loops and adapt

Track failures by **mode, location, position, action, and target**. A failure rules out only the observed attempt; it does not prove an entire map or route is impossible.

After one blocked move, failed transition, or failed skill call, change the approach based on new evidence. After **two actions without verified progress**, stop and reassess the newest state, map or battle screen, and tool result. Do not disguise a repeated failed attempt as a new plan by changing the wording.

Before the next navigation attempt, identify:

1. The verified current mode, location, and position.
2. What the previous action or skill actually accomplished.
3. The specific waypoint or exit the next action advances toward.
4. What live map evidence supports the route.
5. What will be done differently if the attempt fails or is interrupted.

Distinguish actual progress from activity:

- A battle turn can make progress even when coordinates do not change, if battle state changes.
- A navigation skill can make partial progress without reaching its target.
- Reaching an open tile, receiving a successful tool response, or moving around within the same pocket is not progress toward the badge unless it advances a verified route.
- For navigation, verify movement using the newest state and skill endpoint; for battle, verify using the battle screen and state changes.
- If the latest observation conflicts with prior reasoning, discard the reasoning—not the observation.

If no supported route is apparent after bounded checks, inspect relevant map/warp data or memory, or build/fix a navigation skill. Do not wander aimlessly, repeatedly test the same failed skill, or revive an unrelated objective without evidence.

## Memory and learning

Store durable observed mechanics, locations, and successful strategies. Mark untested explanations as hypotheses. Record meaningful failed tests with the exact mode, position, approach, and result; do not turn one failed alignment into a claim that an entire route is impossible.

Read relevant memory when it could change the next decision, but do not reread the same entry without new evidence. Distinguish remembered route knowledge from executable skill capability. Trust fresh observations over memory or stale skill output when they conflict.

When navigation reveals a remembered corridor or skill does not work as expected, record the **observed endpoint, interruption, or blocked alignment**. Do not store a speculative explanation as verified route knowledge. If a skill is missing or repeatedly underperforms, update or replace it rather than continuing to call it.

## Final decision check

Before acting, determine:

1. What do the **newest screenshot and state** say about mode, location, position, party, and battle phase?
2. Could a trajectory summary or skill report be stale? What is the best evidence for the actual endpoint?
3. What specific action advances the Boulder Badge goal?
4. What observable result will verify progress?
5. Has this exact move, target, or approach already failed from this state?
6. If the action fails or is interrupted, what different evidence-supported response will replace it?

Then take the action supported by current evidence. Do not assume a tool result changed the game, accept partial navigation as arrival, or mistake repeated movement for a plan.
