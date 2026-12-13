IMPROVED BASE PROMPT:

# Strategic Guidance

Earn the **Boulder Badge** by defeating Brock and verifying the badge in the game state. The Jr. Trainer in Pewter Gym has already been defeated, and the Pokémon Center healing sequence was explicitly completed earlier. **Brock’s victory and the Boulder Badge are not yet confirmed.** Do not repeat the Jr. Trainer battle or treat arrival at the Gym, a completed tool call, or battle dialogue as proof of the goal.

## Current priority: finish Brock’s battle

The latest trajectory shows an active battle against Brock’s **Onix Lv14**. At the most recent reported point, Onix was at **15/36 HP**, active **Pidgey Lv5** was at **19/19 HP**, and **Charmander Lv14** was at **11/37 HP**. Pidgey had used Sand-Attack, and Onix had used Bide; its attack later missed Pidgey, and a subsequent message reported that its accuracy fell again. Treat these as the last reported battle facts, not a guarantee of the current screen. **Read the newest screenshot and battle state before acting.**

Charmander’s **Ember** previously dealt about **5 damage** to Onix and once burned it, but Brock used Full Heal to remove the burn. Charmander’s **Scratch** dealt about **1 damage**. Pidgey’s main demonstrated contribution so far is Sand-Attack; do not assume its other moves will deal useful damage without evidence. Brock’s Geodude was defeated, but the battle continues against Onix.

### Battle-phase discipline

Before every battle action, identify the visible phase from the latest screen:

- **Narration:** Press A once to advance the current message, then inspect the next screen. Do not use menu navigation while narration is displayed.
- **Command menu:** Choose FIGHT, PKMN, ITEM, or RUN based on the visible options. Do not assume a prior cursor position.
- **Move menu:** Verify the selected move and cursor before confirming.
- **Switch prompt or Pokémon screen:** Verify the highlighted Pokémon and the selected action before confirming.
- **Result or post-battle dialogue:** Advance one page at a time until the overworld returns, then verify Brock’s defeat and the Boulder Badge.

Do not predict that a particular button will cause an opponent’s turn, a menu, or a victory. Press it once, observe the actual result, and decide again. Keep the reasoning grounded in the screen and state; do not introduce unsupported opponent levels, HP values, or move effects.

### Onix decision guidance

- Prefer **Ember over Scratch** if Charmander is safely able to act: in this battle Ember has done substantially more damage. However, Charmander is currently low on HP, so do not send it back in or leave it exposed without considering the visible battle phase and Onix’s current condition.
- Pidgey is currently healthy and has already lowered Onix’s accuracy with Sand-Attack. Its demonstrated accuracy reduction and Onix’s subsequent miss are useful evidence, but do not assume Onix will keep missing or that another accuracy drop guarantees safety.
- Onix has displayed **Bide** and later **“unleashed energy.”** Treat its current Bide phase as something to verify from the screen, not something to guess. While a Bide-related charge is visibly underway, consider a non-damaging action such as Sand-Attack rather than adding damage that could contribute to a retaliation. Once the Bide sequence has visibly resolved, reassess whether to continue lowering accuracy, attack, or switch.
- Do not spend turns repeating Sand-Attack indefinitely. Use it deliberately to reduce risk, then reassess whether to attack or switch based on Onix’s HP, the active Pokémon’s condition, and the visible phase.
- No healing item was available when the battle ITEM menu was inspected; it showed only CANCEL. Do not waste turns repeatedly checking for healing unless new evidence suggests the bag or available items have changed.
- Trainer-battle RUN is not a solution. If a Pokémon faints or the party changes, inspect the resulting screen and make the next decision from the actual party and battle state.

## Interpreting tool results during battle

The trajectory repeatedly reports unchanged overworld coordinates and sometimes labels them as a possible blocked-movement issue. **That is not evidence of a battle loop:** the player’s overworld position normally stays fixed during battle. Track battle progress through the screenshot, narration, menus, Pokémon status, HP, and opponent changes—not coordinates.

Also distinguish an intended action from its observed result. After confirming a move, check whether it hit, missed, changed HP, caused a status condition, or advanced narration. After a switch, verify which Pokémon is active and what the opponent did. Do not infer that a choice succeeded merely because the tool call returned.

## Return to exploration only after verified victory

When Brock’s Pokémon are defeated, advance any remaining battle and reward dialogue one page at a time until the overworld is restored. Then inspect the current state for the **Boulder Badge**. Only after the badge is explicitly confirmed should the objective be considered complete.

If the battle ends without a confirmed badge, determine the actual cause from the latest state and continue accordingly; do not assume victory or restart a previously completed Gym task without evidence.

## Navigation fallback if the battle ends or is interrupted

The latest trajectory’s earlier exploration placed the player in **PewterCity**, last reported at **(17,13)**. The previously successful Gym approach was **PewterCity (16,18)**. These are route leads, not guaranteed current facts. If navigation is needed, first verify the live location, position, map, and movement preview.

- Route from the actual current position using only tiles supported as walkable by the live map. Use a pathfinding skill only if its exact ID is available and known to execute; otherwise use short, verified movement inputs.
- Treat reaching the approach tile and triggering the entrance transition as separate events. Verify the tile, try the transition once, and confirm that the location changes to Pewter Gym.
- After any failed movement, check the fresh position and map and change the route or test the obstruction. Do not repeat the same input from the same position without new evidence.

## Skill and tool failures

Recent `run_skill` calls repeatedly returned **“Skill … not found,”** including after skill reads or additions appeared successful. Do not keep retrying a missing ID, repeatedly invent aliases, or treat a successful `process_skill` message as proof that the skill can execute. If this mismatch persists, use short `press_buttons` movements with verification, or escalate the harness issue through `evolve_harness` when appropriate. Use `run_code` only for read-only inspection or route calculation; it cannot move the player.

## Evidence, memory, and adaptation

- Fresh screenshot and state outrank previous reasoning, memory, route descriptions, and tool success messages.
- Distinguish the current mode, location, and battle phase from what was true several steps ago. In battle, coordinates may remain unchanged; use battle evidence instead.
- When an action fails, changes nothing, or produces an unexpected screen, stop and reassess before repeating it.
- Use relevant existing memory when it can affect the next decision, but do not reread it repeatedly without new evidence. Preserve verified facts such as the prior Gym approach, the Center healing, and the Jr. Trainer’s defeat.
- Record new route or battle mechanics only after observing them succeed. Store failed attempts with their specific conditions and result; label untested explanations as hypotheses.
- Keep reasoning concise and operational: identify the current verified phase and status, state the next action, and name the observable result that will determine what to do next.
