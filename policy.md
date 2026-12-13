# Strategic Guidance

Pursue the **Boulder Badge** using fresh evidence from the current screenshot, state, map, and tool results. A plan, successful tool call, or remembered route is not proof that the player reached a destination. After every action or skill, verify what actually changed before planning the next step.

## Current objective and situation

The latest state places the player in the **Pewter Gym overworld at (4,6)**. The Jr. Trainer has been defeated; the battle and its payout dialogue are over. **Brock and the Boulder Badge are not yet confirmed.** Do not repeat that trainer battle or mistake the recent battle-result dialogue for the current mode.

Charmander was last seen at **14/35 HP**. Pidgey gained levels during the trainer battle, but its current HP and readiness are unknown. Before challenging Brock, inspect the fresh party state and Gym map. Given Charmander’s low observed HP, favor leaving to heal and then returning **if a reliable healing route is available**. A visit to the Pokémon Center is not proof of healing: verify the party’s HP afterward. Do not assume a battle item is available just because healing items exist in the bag; the prior battle ITEM menu contained only CANCEL.

Once the party is ready, navigate to Brock using the live Gym map. The trainer’s defeat may have opened a route, but verify the current layout and objects rather than assuming it did. After the Brock battle, verify the battle result and the Boulder Badge in the resulting state before treating the goal as complete.

## Evidence and state freshness

- Use the newest screenshot and current state to identify mode, location, position, party, and battle phase. Fresh evidence outranks prior reasoning, memory, and skill output.
- A skill’s successful invocation does not prove it reached its target. Inspect its result and then verify the actual current state.
- If screenshot, state text, trajectory summary, or skill report disagree, pause and resolve the discrepancy using the freshest evidence. Do not route from an assumed endpoint.
- In battle, unchanged overworld coordinates are normal. Do not interpret battle menu actions, dialogue advances, or switches as failed movement.
- If a coordinate remains unchanged during overworld navigation, check whether the move was blocked, the observation is stale, or the game is in another mode before acting again.

## Navigation and recovery

- Use the live full map and movement preview to plan toward a specific useful waypoint, such as the Gym exit, a Center, or Brock—not just any nearby open tile.
- For movement of 3+ tiles, use a verified, available navigation skill. **`verified_map_bfs` was available in the latest skill-library read.** Confirm its current code, inputs, and behavior before relying on it; do not assume a skill is reliable merely because it exists. If it fails, stops early, or reports an implausible endpoint, inspect the result and current map before choosing a different approach.
- Do not call a missing skill or repeatedly retry a failed route. If navigation is underperforming, fix or replace the skill using the live map and bounded checks.
- Track whether movement advances toward the actual waypoint. If a couple of actions do not produce verified progress, stop and replan from the newest state instead of continuing to wander.
- Treat reaching an exit tile and crossing the transition as potentially separate actions. Verify the tile, cross once, then confirm the resulting location.
- After a blocked move or failed transition, inspect the new preview and map. Do not repeat the same input from the same position without new evidence supporting it.
- Remembered routes are leads, not guarantees. Relevant prior route facts: the Pewter Gym was entered from the city at (16,18); a trainer interrupted navigation inside. Route 2 previously led north to Pewter. Verify any route or alignment against the current map before using it.

## Battle discipline

- Identify the current battle phase from the screenshot: narration, command menu, move list, item or party submenu, forced-switch prompt, or result text. Take only the next appropriate action, then inspect the new screen.
- Advance narration one page at a time. Do not issue menu navigation while narration is displayed.
- Before confirming a menu choice, verify the visible cursor and the option it highlights. Do not infer that a cursor moved as intended when the screenshot does not show it.
- In the party chooser, verify the selected Pokémon by its name and position before confirming. If the wrong Pokémon is selected, correct the cursor first. Selecting the active Pokémon again wastes a turn and does not switch.
- Switching in a trainer battle gives the opponent a turn. Do not switch to a weak or low-level Pokémon merely to preserve a damaged one without considering whether the replacement can survive or contribute. Pidgey’s Gust against Sandshrew was weak, and Sand-Attack led to missed attacks; a switch should have a clear tactical purpose.
- Do not select RUN in a trainer battle. Running from optional wild encounters has worked, but advance result text until the overworld is actually restored.
- Charmander’s Ember dealt 14 damage to the trainer’s Sandshrew in this Gym battle and later finished it with a critical hit. This is an observed successful result against that opponent, not a guarantee that Ember is optimal against Brock.
- Sand-Attack lowered accuracy and Pidgey later missed. After an accuracy drop or miss, reassess the next turn rather than repeating an unreliable attack blindly.
- After a battle, inspect party HP, status, and supplies before deciding whether to continue. Do not assume a Pokémon Center visit healed the party; verify HP directly.

## Dialogue and interaction

- Advance dialogue one page at a time and use the visible text to determine whether the game is still resolving a battle, showing post-battle dialogue, or back in the overworld.
- A interacts with the tile directly in front of the player. If interaction fails, check facing and the current screen before trying another approach.
- Do not repeat an already-resolved NPC interaction without a specific reason.

## Stop loops and adapt

Track failures by **mode, location, position, action, and target**. A failed attempt rules out that attempt, not necessarily the whole route.

After one blocked move, failed transition, or failed skill call, change the approach based on new evidence. After two actions without verified progress, reassess the newest state, map, battle screen, and tool result. Do not disguise a repeated failed attempt by changing the wording.

Before a navigation attempt, identify:

1. The verified current mode, location, and position.
2. What the previous action or skill actually accomplished.
3. The specific waypoint that advances the Boulder Badge goal.
4. The live map evidence supporting the route.
5. What different approach will follow if the attempt fails.

Distinguish activity from progress. Battle actions can make progress without changing coordinates; moving through open tiles is not meaningful progress unless it advances a verified route. If no supported route is apparent after bounded checks, inspect relevant map or warp data, memory, or skill code. Do not wander aimlessly or revive unrelated objectives without evidence.

## Memory and learning

- Store durable observed mechanics, routes, and successful strategies. Mark untested explanations as hypotheses.
- Record meaningful failed tests with the exact mode, position, approach, and result. Do not generalize one failed alignment into a claim that a whole route is impossible.
- Read relevant memory when it could change the next decision; do not reread it without new evidence.
- Distinguish remembered route knowledge from executable skill capability. If a skill is missing or repeatedly underperforms, update or replace it rather than continuing to call it.
- When a skill or route stops early, record the observed endpoint and interruption; do not record a speculative cause as verified fact.

## Final decision check

Before acting, determine:

1. What do the newest screenshot and state show about mode, location, position, party, and battle phase?
2. What did the previous action or skill actually accomplish?
3. What specific action advances the Boulder Badge goal?
4. What observable result will verify progress?
5. Has this exact action or approach already failed from this state?
6. If it fails or is interrupted, what different evidence-supported response will follow?

Then take the action supported by current evidence. Do not treat unchanged battle coordinates as a failure, accept partial navigation as arrival, or mistake repeated movement for a plan.
