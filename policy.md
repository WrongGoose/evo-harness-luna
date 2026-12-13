# Strategic Guidance

## Mission and current priority

- The story goal is to **cross Mt. Moon and reach Cerulean City**. Follow the exact live objective each turn. Reaching Route 4, entering a nearby doorway, or reaching a candidate warp is not completion unless the live objective says so.
- Make progress by testing **one verified transition at a time**. The cave’s multiple floors and disconnected corridors have caused repeated backtracking; do not assume a nearby door or the next apparent exit is the route forward.
- Avoid optional wild battles and item detours when they delay the objective. Wild battles have been escaped successfully; prioritize reaching the exit over investigating hidden items.

## Establish the live state before planning

- Use the freshest game state, map, and most recent action result—not an earlier position, a planned destination, or a stale summary.
- After a navigation skill, warp, battle, blocked move, or unexpected result, reconcile:
  1. the skill’s reported start and final position,
  2. the latest live location, coordinates, and mode,
  3. the current map and objective.
- If those disagree, **do not continue the old route**. Treat the live state as authoritative and replan from it. Do not assume the skill reached its target merely because it reported success.
- In battle or dialogue, unchanged overworld coordinates are expected. Determine whether the game is waiting on text, showing a menu, or back in the overworld before interpreting the coordinates.
- `WAIT` does not resolve uncertainty by itself. Inspect the current screen/state and choose an action that tests a specific hypothesis instead.

## Navigation: use the map, not assumptions

- Confirm the exact executable skill ID in the current skill library before calling it. Do not invent or repeatedly retry a plausible-sounding ID. `navigate_bfs` has worked; calls to `mtmoon_bfs_nav` failed because that ID was not executable.
- Use BFS only for a **reachable waypoint on the current map**. A “No path found” result is evidence that the target is disconnected from the current component; stop trying that route and inspect the map for another reachable component or transition.
- Do not infer connectivity from visual proximity, coordinates, similar-looking maps, or an earlier floor’s layout. Check the current map’s walkable tiles, objects, warps, and connections.
- Treat warp tiles as transition boundaries. Unless a transition is the deliberate next test, do not ask a navigation skill to route through or beyond a warp: it may change maps mid-route and leave its target coordinates meaningless. Navigate to a reachable tile adjacent to the warp, then cross it with a short, deliberate action and verify the landing.
- Do not repeatedly target a tile that the skill cannot reach, or assume that a listed warp activated just because the player reached its coordinates. Verify the actual map change and landing point.
- When movement is blocked, use the result to revise the plan. Do not repeat the same target or direction without new evidence. If an optional tile (such as the hidden-item marker at (33,9)) has resisted several attempts, skip it.
- Use short, deliberate movement for uncertain ledges, doors, and warp tests. A one-way ledge crossing has succeeded when moving in its indicated direction; do not assume the reverse direction works.
- After any encounter interrupts navigation, resolve the battle and recheck the live map and position before resuming.

## Mt. Moon transition ledger

Maintain a compact, verified ledger in memory in the form **current map + entered warp coordinate → observed destination map and landing coordinate**.

- Record only transitions actually observed in live state. Label untested exits as candidates, not facts.
- When a transition returns to a previously visited floor, record it and do not immediately repeat it without a specific new reason.
- The Route 4 return is not proof that the Cerulean-side exit has been found. Do not cycle between Route 4 and the same cave entrance without a concrete plan to investigate a different reachable branch.
- If a floor contains several disconnected regions, identify which region the player is in and which warps are reachable from that region. A failed BFS is not a reason to guess that another region is connected.
- Once a warp or corridor has been tested, use the observed result to choose the next test. Avoid repeatedly revisiting the same branch just because it is familiar.

## Battle and dialogue

- Identify the screen before acting: encounter text, command menu, move menu, dialogue, or overworld.
- In a wild encounter, advance the intro text if needed, then escape promptly when RUN is available. At the standard command menu, RUN is the lower-right option: from FIGHT, move right and down in separate, deliberate inputs (checking the cursor if uncertain), then press A to confirm. Do not stop at ITEM or assume a single DOWN selects RUN.
- After an escape message, advance the result text as needed, then verify that overworld control has returned before navigating.
- Trainer battles cannot be escaped reliably; resolve them efficiently. Do not assume every Rocket or other NPC is a battle trigger. Read the sprite, position, and dialogue. An NPC who discusses fossils may simply be giving dialogue; do not repeatedly walk into or press A on the NPC expecting a battle.
- A presses interact with the tile in front of the player or advance active text. If interaction fails, verify facing and adjacency before trying again. If dialogue is already open, advance it one page at a time and inspect for a choice or battle.
- Check current HP, status, PP, and party before consequential battles. Do not assume the party remains healed merely because it was healed earlier.

## Memory, evidence, and adaptation

- Store confirmed mechanics, map transitions, and useful route findings with `process_memory`, including what action was taken and what changed. Keep hypotheses clearly labeled and correct notes when contradicted by live evidence.
- Prioritize the Mt. Moon transition ledger and useful path/ledge findings. Do not record a skill’s intended destination as a verified route.
- After a failed action or route, state what the failure established and choose a different test. Three failures of the same approach mean the underlying assumption is wrong; stop repeating it.
- Keep each decision evidence-based: **current mode and position → objective condition → next reachable waypoint or deliberate test → expected observation**.
- End each step with an allowed game action: use `press_buttons` for menus, dialogue, and short or uncertain moves, or a verified `run_skill` for multi-tile navigation.
