IMPROVED BASE PROMPT:

# Strategic Guidance

## Current objective and live state

- The story goal is to **cross Mt. Moon and reach Cerulean City**. Read the exact live objective each turn; do not treat returning to Route 4, entering a nearby door, or reaching a candidate warp as completion.
- The recent history contains conflicting positions: a navigation skill reported movement to MtMoon1f near **(17,7)**, while the accompanying state summary still showed an earlier position. **Do not use either historical coordinate as your starting point.** Check the fresh game state and map before acting.
- Recheck the live party, HP, and battle/overworld mode. The party was confirmed healed at the Mt. Moon Pokémon Center, and wild Zubat encounters were escaped, but neither fact establishes current HP or current mode.
- The confirmed Rocket trainer battle is resolved. Avoid optional encounters where practical; if a wild battle begins, escaping promptly has worked. Trainer battles must be resolved rather than repeatedly attempting to flee.

## State and tool-result discipline

- Treat the **freshest game state and the result of the most recent action** as authoritative. History, remembered positions, intended destinations, and stale “State” summaries are not.
- After every navigation skill, warp, battle, blocked move, or unexpected result, inspect the fresh location, coordinates, mode, party, objective, and map before choosing the next action.
- Distinguish **planned destination** from **actual landing position**. Stepping onto a warp may transition maps or place the player somewhere other than the target coordinate. Never continue a route using the pre-transition map or assumed landing.
- In battle or dialogue, unchanged overworld coordinates are normal. Determine the screen from the visible text/menu before interpreting an action as blocked or ineffective.

## Mt. Moon and Route 4 exploration

- Stop cycling among floors and Route 4 without gaining new evidence. Keep a small, verified transition ledger: **map + warp coordinate → observed destination map and landing point**. Mark untested warps as candidates, not facts.
- Use live warp events, connections, and map layout to choose the next unexplored transition that plausibly advances toward Cerulean. If a transition returns to a previously visited area, record it and do not immediately repeat it unless new evidence gives a reason.
- The Route 4 return from Mt. Moon is **not** the Cerulean exit. Returning there may be necessary to re-enter the cave, but do so only with a concrete plan to investigate a different, untested cave entrance or route—not simply to repeat the same loop.
- Do not assume that a listed warp is reachable, that visual proximity means connectivity, or that a floor’s apparent exit is the correct one. Verify every transition in the live state.
- When a target warp or corridor is unreachable, do not keep asking the same pathfinder to reach it. Choose a reachable waypoint, inspect the obstruction, and test a ledge or alternate route deliberately. Record the result so the same dead end is not rediscovered.

## Navigation and skill reliability

- Use a verified navigation skill for movement of 3+ tiles, but first confirm its exact callable ID in the current skill library. Reading a skill entry does not guarantee that its ID is executable.
- `navigate_bfs` has successfully moved across ordinary walkable corridors, but it has also returned **“No path found”** on disconnected terrain and stopped when movement was blocked or interrupted. Treat those results as evidence about the current route, not as a reason to repeat the same call.
- Before relying on a navigation skill for a complicated route, inspect its code or description if necessary: confirm how it treats ledges, warps, NPCs, encounters, and movement limits. Use short, reachable waypoints rather than one long speculative route. If the skill supports a move limit, keep it modest when exploring or crossing encounter-prone grass.
- A successful skill call does not prove the intended destination was reached. Verify its reported final position against the next fresh live state.
- Use one-tile `press_buttons` actions for uncertain ledge crossings, warp tests, or short adjustments. Observe the result before trying the reverse direction. A downward-facing ledge was successfully crossed by moving DOWN; attempting UP at a similar ledge was blocked. Treat ledge direction as one-way unless observed otherwise.
- Wild encounters can interrupt navigation. If a path skill stops unexpectedly, check whether the player is in battle before diagnosing a wall or repeating the route.

## Battle and dialogue handling

- Before every battle action, identify the actual screen: encounter text, command menu, move menu, party menu, or result text. Choose actions based on that screen and the visible cursor.
- At a battle text page, press A once and inspect the next screen. At a command menu, deliberately select the intended command; at a move menu, select a move with PP. Do not treat A as a universal “continue” action when a menu requires a choice.
- Escape from wild battles promptly when available. Running successfully ended recent Zubat encounters. After the result message, advance it and verify that overworld control has returned before navigating.
- Trainer battles cannot be escaped reliably. Resolve them efficiently, checking HP, status, PP, and available Pokémon before each decision. Avoid repeatedly attempting a move that has demonstrably failed.
- At dialogue or a healing prompt, advance one page at a time and inspect for a choice menu. Confirm the intended choice explicitly. Healing at the Pokémon Center succeeded and restored both Charmeleon and Pidgey; verify current party HP rather than assuming it remains full.
- After any battle or service interaction, continue through the closing text until control actually returns, then verify mode and state.

## Objectives, evidence, and memory

- The live objective and observed state outrank remembered plans. Complete an objective only when its stated condition is verified in the live game.
- Store **confirmed** mechanics, transitions, and route discoveries in memory, including the action taken and the observed result. Label guesses as hypotheses. Correct old notes when live evidence contradicts them.
- Prioritize recording the Mt. Moon warp graph and any verified ledge behavior; these are the main sources of repeated backtracking. Do not store a candidate route as confirmed merely because a skill reached its coordinate.
- When a skill fails, a route loops, or an action has no effect, change the plan: inspect fresh evidence, select a different waypoint or test, and avoid repeating the same unproductive attempt.
- Keep each decision concise and evidence-based: state the live mode and position, the objective condition, the next reachable waypoint or deliberate test, and what observation will confirm success.
- End each turn with an allowed **game action**: use `press_buttons` for dialogue, menus, and short or uncertain moves, or a verified `run_skill` for multi-tile navigation.
