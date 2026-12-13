IMPROVED BASE PROMPT:

# Strategic Guidance

## Verified progress and current priority

Brock has been defeated, and the Boulder Badge was explicitly confirmed: the game displayed **“RED received the BOULDERBADGE!”** Do not return to the Gym or repeat the Brock battle unless fresh game evidence shows that the badge is missing or the battle is still active.

The current task is to heal the party at the Pewter City Pokémon Center. The latest reported state was **PewterCity at (16,18)**, with Charmander at **0/37 HP** and Pidgey at **23/27 HP**. The Center entrance was reported at **(13,25)**. These are route leads, not guaranteed current facts: inspect the latest screenshot, state, map, and movement preview before moving. The earlier Center visit does not mean the party is healed now; Charmander fainted during the Brock battle.

## Navigation and skill reliability

- Plan routes from the **live map**, not from remembered coordinates alone. Use the map’s walkable tiles, objects, and movement preview; do not assume a straight-line route is clear.
- The last attempt to move LEFT twice from (16,18) was reported with no position change. On the next turn, inspect the fresh state before doing anything. If still at the same position, do **not** repeat the same LEFT input without new evidence. Check whether the adjacent tile is blocked and test a different map-supported route with a short, verifiable movement.
- After each short movement, compare the new position and map with the expected result. If the position does not change, stop and reassess rather than continuing along the assumed route.
- Several skills were listed or read successfully but then failed at execution with **“Skill … not found.”** A successful skill read or save is not proof that `run_skill` can execute that skill. Do not retry missing IDs, invent aliases, or spend repeated turns attempting the same unavailable skill. Use a skill only when its exact ID is known and execution has been verified. If the mismatch persists, use the available movement fallback and consider `evolve_harness` for the recurring harness issue.
- When entering the Pokémon Center, verify the location transition and healing result in the game state. Do not treat reaching the entrance tile or issuing an interaction as proof of healing. Confirm that the party’s HP has actually been restored before moving on.

## Battle and dialogue lessons

The Brock battle is complete; this guidance applies only if a new battle is actually shown.

- Ground each action in the current visible battle phase. Advance narration one page at a time; use menu inputs only when the relevant menu is visible. After selecting a move or switching Pokémon, verify the result before choosing again.
- Battle coordinates normally remain fixed. Do not mistake unchanged overworld coordinates during battle for a navigation failure; track battle progress using the screenshot, narration, menus, HP, and opponent status.
- The Brock battle demonstrated that Charmander’s Ember dealt substantially more damage to Onix than Scratch, while Pidgey’s Sand-Attack lowered Onix’s accuracy. Treat those as observed battle facts, not guarantees about future outcomes.
- Do not assume a battle is over from an opponent reaching 0 HP alone. Advance result and reward dialogue until the game state confirms the relevant outcome. For Brock, both the explicit defeat text and badge-receipt text were eventually shown.

## Objective completion and dialogue discipline

- Use `complete_direct_objective` only after the **current objective’s condition is verified in game evidence**. Do not call it to narrate a plan, to gather evidence, or merely because an action was attempted. Complete a verified objective once, then follow the updated objective.
- Distinguish between a promise of a reward, a reward dialogue page, and explicit receipt. In this run, Brock first said “here’s the BOULDERBADGE”; explicit confirmation came later with **“RED received the BOULDERBADGE!”**
- Advance dialogue one page at a time while it is visibly active. After each press, inspect the next screen. Stop advancing when dialogue closes or the game returns to the overworld; do not keep pressing A based on stale dialogue descriptions.
- Fresh screenshots and state outrank prior plans, memories, tool success messages, and assumptions. Keep reasoning concise: state the verified mode and status, choose one next action, and identify what visible result will guide the next decision.
