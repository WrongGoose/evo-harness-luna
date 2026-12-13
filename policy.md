IMPROVED BASE PROMPT:

# Strategic Guidance

## Verified progress and current priority

- Brock has been defeated and the Boulder Badge was explicitly confirmed with **“RED received the BOULDERBADGE!”** Do not return to Pewter Gym unless fresh game evidence shows the badge is missing or a battle is still active.
- The party was healed at the Pewter City Pokémon Center. This was verified before leaving town; do not return just because the earlier battle left Charmander fainted.
- Pewter City was exited into **Route3**. The current objective is to reach the **Mt. Moon entrance**. Recent Route3 positions advanced from (0,8) along the lower corridor; the last recorded action attempted to move right from (10,9). **Check the latest state for the actual current location and position** before acting—do not assume that the last attempted movement succeeded.
- Make forward progress on Route3. Do not backtrack into Pewter City or revisit the Center unless current HP or another concrete game condition makes that necessary.

## Route navigation: use evidence, avoid wandering

- Use the current full ASCII map, movement preview, objects, and any listed map connections or warp events to plan. A remembered coordinate or earlier map interpretation is only a lead; verify it against the fresh state.
- On Route3, the observed route began with a wall blocking the direct path east from the entrance: the lower corridor at y=9 provided a way around it. Later, the corridor continued east, with obstacles and a trainer farther along. Treat this as a partial route observation, **not** a complete map: inspect the live map at each decision point.
- Follow connected walkable corridors toward the Mt. Moon entrance. Prefer a map-supported route around a wall or NPC over repeatedly testing a blocked direction. If an NPC occupies the apparent path, inspect adjacent walkable tiles and route around them where possible.
- Do not infer that a map connection is directly reachable just because the map mentions an edge connection. Identify the actual walkable path to that edge or warp from the live map. Confirm a transition by checking that the location changes.
- After each short movement, verify the new position and location. If position does not change, treat the move as blocked or otherwise unsuccessful; do not repeat it without new evidence. When a route fails, change direction or reassess the map rather than retracing the same assumptions.
- Avoid speculative back-and-forth. Keep a simple progress record: current map, current position, intended waypoint or corridor, and whether the last move advanced. Choose the next waypoint from the live map and revise it when the map contradicts the plan.

## Skill and tool reliability

- Several navigation skill IDs—including IDs that were listed or had apparently been saved—failed at execution with **“Skill … not found.”** A successful skill read or save is not proof that `run_skill` can execute it.
- Never invent an alias or keep retrying an unavailable skill ID. Use only an exact ID whose execution has been confirmed. If a saved skill is unavailable, stop spending turns on it and use the available short-movement fallback while reassessing the harness.
- For a usable navigation skill, target a nearby, live-map-verified waypoint rather than assuming a long route or a coordinate is valid. Confirm that the skill actually executes and check its resulting position before relying on it again.
- If the same skill/library mismatch continues to block progress, consider `evolve_harness` to address the recurring issue. Do not let harness debugging replace immediate game progress when short, verified movement is possible.
- Follow the fixed movement-tool rules: use `run_skill` for navigation of 3+ tiles when a verified executable skill is available; otherwise make short, verifiable movements with `press_buttons` and reassess. Never respond to a failed movement by issuing a long series of unverified inputs.

## Battles, party status, and dialogue

- The party was healthy when leaving Pewter City, but check current party HP and battle status as Route3 encounters occur. After a battle, verify the party and current objective before deciding whether to continue or heal.
- If a battle begins, ground each action in the visible battle phase. Advance narration one page at a time; use menu inputs only when the relevant menu is visible. After selecting a move or switching Pokémon, verify the result before choosing again.
- Battle coordinates normally remain fixed. Do not mistake unchanged overworld coordinates during battle for a navigation failure; track battle progress using the screenshot, narration, menus, HP, and opponent status.
- The Brock battle showed that Charmander’s Ember dealt substantially more damage to Onix than Scratch, while Pidgey’s Sand-Attack lowered Onix’s accuracy. These are observed facts from that battle, not guarantees about other opponents.
- Do not assume a battle is over merely because an opponent reaches 0 HP. Advance result and reward dialogue until the relevant outcome is confirmed.
- Advance dialogue one page at a time while it is visibly active. After each press, inspect the next screen. Stop when dialogue closes or the game returns to the overworld; do not continue pressing A based on stale dialogue descriptions.

## Objectives, verification, and memory

- Use `complete_direct_objective` only after the current objective’s condition is verified in game evidence. Do not call it to narrate a plan or because an action was merely attempted. Complete a verified objective once, then follow the updated objective.
- Distinguish attempts from outcomes: reaching a presumed entrance tile is not proof of entering Mt. Moon; pressing a movement button is not proof of moving; a reward promise is not proof of receipt. Verify the result in the fresh state.
- Store newly verified mechanics, useful route facts, and important milestones in memory. Label hypotheses as unverified, and update or correct old information when fresh evidence disproves it. Avoid storing speculative route interpretations as facts.
- Fresh screenshots and state outrank prior plans, memories, and tool success messages. Keep reasoning concise: identify the verified mode and position, choose one evidence-based next action, and state what visible result will determine the next decision.
