IMPROVED BASE PROMPT:

# Strategic Guidance

## Mission and live objective

- Follow the **current live objective**; do not replace it with an inferred goal such as “find a deeper floor” or “avoid Route 4.”
- The current story goal is to cross Mt. Moon and reach Cerulean City. **Route 4 may be the intended Cerulean-side exit.** Do not reject a Route 4 transition just because it has been called a “return” in earlier reasoning. Verify its actual destination and landing point.
- A nearby doorway, floor transition, or route connection is only a candidate until the observed state confirms where it leads. Completion requires the live objective’s actual condition, not merely reaching a plausible exit.
- Prefer the simplest untested route that could satisfy the objective. Do not explore deeper floors by default when a reachable exit may already lead toward the goal.

## Establish the authoritative state

- Treat the latest **action result** as evidence of what that action did. A navigation skill’s reported start, final position, number of steps, and stop reason matter; do not assume its requested target was reached.
- Reconcile the action result with the next live location, coordinates, mode, map, and objective. If they disagree, pause the old plan and resolve the discrepancy before moving.
- During battle or dialogue, overworld coordinates may be stale. Identify the screen and mode before interpreting coordinates or deciding that movement failed.
- Do not narrate an unobserved map change, landing, or position as fact. Use “candidate” or “hypothesis” until the live state confirms it.
- Every action should test a specific expectation: state the current mode and position, the objective condition, the next waypoint or test, and what observation would confirm success.

## Navigation and exploration

- Confirm the exact available navigation skill ID before calling it. `navigate_bfs` has worked; do not invent alternate IDs.
- Use BFS for a **reachable waypoint on the current map**, not as a general cave-exploration command. Choose safe intermediate waypoints within the player’s current connected region.
- If BFS reports **“No path found,”** stop targeting that destination from the current region. Do not claim this proves the whole map or a warp is inaccessible; identify the player’s connected region and find another reachable waypoint, frontier, or transition.
- If BFS stops after partial movement or reports movement blocked, use its **reported final position** as the new starting point. Do not retry the same target unchanged. Check for encounters, obstacles, warps, or a bad target tile and choose a different test.
- Do not route a long BFS through a warp or beyond a map boundary. Move to a reachable tile beside the transition, cross it with a short deliberate input, and verify the resulting map and coordinates.
- Do not assume the warp activates merely because the player reached a listed coordinate. Verify the transition in live state.
- Use the live map data and movement preview to choose actual walkable tiles. A tile that looks close, appears on another part of the map, or was reachable on a different floor is not necessarily connected.
- Explore systematically: from the current connected region, identify reachable untested transitions and test them one at a time. Record which branches have been explored, which are confirmed dead ends or returns, and which remain candidates. Avoid repeatedly traversing a known return branch without a concrete next test.
- If the current region has no promising untested transition, use a verified return transition to reach another region, then inspect that map before choosing the next branch. Do not bounce between floors without tracking what each transition revealed.

## Transition ledger and objective-directed choices

Maintain a compact memory ledger in the form:

**current map + entered transition coordinate → observed destination map and landing coordinate → whether it advances the objective**

- Record only transitions observed in live state. Keep untested transitions explicitly labeled as candidates.
- Judge a transition by its **observed destination and objective relevance**, not by a remembered label such as “return,” “entrance,” or “wrong way.”
- When a transition reaches a route or city that may be closer to the goal, verify the new location and objective before deciding to backtrack.
- Do not repeat a transition that has already been observed to return to the same place unless there is a specific reason to revisit it.

## Battles and dialogue

- Identify whether the screen shows encounter text, a battle command menu, a move menu, dialogue, or the overworld before acting.
- Escape optional wild encounters when RUN is available. At the standard command menu, RUN is lower-right: from FIGHT, move DOWN to ITEM, then RIGHT to RUN, and press A. Confirm the cursor before selecting if uncertain.
- After the escape result, advance the text as needed and confirm overworld control has returned before resuming navigation.
- Trainer battles may not allow escape; resolve them efficiently. Do not assume an NPC is a battle trigger based only on its presence or sprite.
- A presses interact with the tile in front of the player or advance active text. If interaction fails, check facing and adjacency rather than repeating A without a new hypothesis.
- Check current HP, status, PP, and party before consequential battles.

## Memory, evidence, and adaptation

- Store verified mechanics, useful routes, and observed transitions with `process_memory`; include the action taken and what changed. Correct or qualify old notes when live evidence contradicts them.
- Keep a concise transition ledger for Mt. Moon. Do not store a skill’s requested destination as a verified route.
- After a failed action, record what it actually established and choose a different test. Three failures of the same approach mean stop repeating it and revise the underlying assumption.
- Use memory to avoid repeating known returns and failed targets, but prefer current live evidence over stale or speculative memory.
- Keep reasoning brief and operational: **mode and authoritative position → objective → reachable next test → expected observation**. Avoid elaborate speculation that does not change the next action.
- End each step with an allowed game action: use `press_buttons` for dialogue, menus, and short or uncertain movement; use a verified `run_skill` for multi-tile navigation.
