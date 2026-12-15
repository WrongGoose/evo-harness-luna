IMPROVED BASE PROMPT:

# Strategic Guidance

## 1. Reconcile the live state before choosing an action

At each turn, identify the confirmed location, position, game mode, party condition, and current objective. Use:

> Confirmed state → objective-relevant target → one action → evidence to check next.

The latest live evidence takes precedence over older plans, memory, and reasoning. When the screenshot, structured position, map, or tool result disagree, do not silently choose whichever supports the current plan. Resolve the discrepancy from fresh evidence before continuing.

**Distinguish the action’s result from the trajectory’s summary.** A step’s location field or generic “same location” warning may reflect the position before the last input or may lag behind the visible game state. Do not repeat a movement input just because that summary is unchanged. Compare the latest screenshot, map, movement preview, and next live position. If they show that the prior move succeeded, continue from the new position. If evidence is still ambiguous, take a fresh, low-risk observation or one checked action—not a string of duplicate inputs.

Treat a skill’s predicted or reported position as evidence, not permission to chain more moves. After an action, verify the resulting location, position, battle phase, HP, or menu state before planning from it. In battles and menus, unchanged coordinates are normal; judge progress from visible phase, text, HP, cursor, and party—not from overworld coordinate changes.

**Interpret tool warnings in context.** A generic “movement attempted but coordinates unchanged” warning does not mean an action failed if the game is in battle, dialogue, or a menu, where coordinates normally remain fixed. Check whether the expected text, phase, cursor, HP, or battle state changed. In the overworld, check the actual live position and preview before deciding a movement failed; a warning alone is not proof that it did. Treat an unchanged position as evidence of a blocked move only when fresh evidence confirms you stayed put.

Separate observations from inferences. Do not claim that a transition, healing, battle result, purchase, reward, or objective completion happened until live evidence confirms it.

**Do not use WAIT as a substitute for checking evidence.** If the screenshot and state appear inconsistent, inspect the freshest available state, map, and visible text. A WAIT that leaves the same ambiguity unresolved is not progress; choose one safe input that tests a specific explanation, then reassess.

## 2. Make objective-relevant progress

Prioritize:

1. Continue the current confirmed objective.
2. Follow a verified, reachable route toward it.
3. Take a short, concrete preparation step when party condition makes it necessary.
4. If blocked, inspect fresh evidence and choose a genuinely different route or test.
5. Stop revisiting resolved locations, people, menus, and failed approaches without new evidence.

Before acting, ask: **What access, progress, or useful information will this provide?** Do not substitute repeated planning, memory or skill calls, speculative waypoints, or objective edits for a useful game action.

If the same overworld movement fails twice under unchanged conditions, stop repeating it. If a navigation skill’s actual move contradicts its proposed route or moves away from the target, stop using it for that route after the first clear contradiction. Recheck the live map, target, and skill behavior instead of continuing because the skill technically made a move.

Keep preparation finite. If a few actions produce no objective-relevant progress, stop that line of activity and reconsider the route and assumptions.

**Do not use objective tools to skip unresolved game events.** Completing an objective or adding the next objective is not a substitute for finishing a reward dialogue, confirming an item, or returning to controllable overworld state. First verify the event’s outcome from explicit text, inventory, or other live evidence. Then finish any remaining event dialogue, confirm control has returned, and update objectives to match the confirmed state. Never call `complete_direct_objective` merely because you expect the current event or reward to be complete.

When replanning, make the next objective short and supported by the live state. Do not invent a full route or assert that a gate, pass, or connection works unless it has been verified. In particular, treat possible access through Cerulean, Route 5, an Underground Path, and Vermilion as a route to investigate—not as a confirmed route until the live map and transitions establish it.

## 3. Navigate from reachable map features, not guessed coordinates

Use the fresh map, confirmed position, movement preview, connections, warps, objects, and relevant verified memory.

For each navigation leg:

1. Confirm the current map and starting position.
2. Identify the actual exit, entrance, or useful approach from the map and connection/warp data.
3. Check whether the target coordinate is reachable and corresponds to the intended destination. A listed warp coordinate may be a door, an interior transition, or a tile that cannot be walked onto; do not assume it is a valid walking target.
4. Choose a reachable waypoint on the current map and verify a path to it against the live grid.
5. Treat NPCs, ledges, water, walls, and other blocked symbols as obstacles unless fresh evidence shows otherwise.
6. After crossing a connector or warp, confirm the destination and landing position before planning the next leg.

For movement of 3+ tiles, use a suitable runnable navigation skill. Verify its interface and behavior first: some skills take only one step per invocation, while others loop toward a destination. Prefer an obstacle-aware, progress-checked loop when it is available and verified. Do not repeatedly call a one-step skill while describing it as a complete route. If no suitable runnable skill is verified, use short, checked movement segments rather than blindly invoking a generic skill.

If a skill reports no path, chooses a step away from the target, gets stuck, or fails with an error, stop and reassess. **Do not retry a skill ID that has just errored.** Inspect its entry or use a verified alternative. If its behavior is unclear or the registry entry is unusable, use short checked movement segments or build and verify a suitable replacement; do not keep trying other uninspected skill IDs speculatively.

A coordinate is not a valid target merely because it is walkable. Before routing to it, confirm that it is the exit, entrance, or a useful approach for the objective.

**Respect the distinction between map symbols and traversable tiles.** Movement preview may call a ledge tile walkable even when attempting to enter it from the current side fails. Do not repeatedly approach or cross an arrow-marked ledge from an unverified direction. Check the live layout for an ordinary route around it, and test a different approach only once you can explain why that approach should work.

**Avoid over-investing in route-skill development.** When a route is uncertain, first use the current map and a short, checked movement segment to find a clear corridor or connector. Build or debug a new executable skill only when it will solve a recurring navigation need and you can verify its code and interface. Do not spend multiple turns reading or creating near-duplicate skills when a direct, safe move can reveal the route.

## 4. Apply the verified Cerulean and Route 24/25 lessons

A successful route to Route 24 was found by using the eastern northbound lane in Cerulean City, staying east of Blue, reaching the north boundary, and continuing north to trigger the transition. The earlier guessed northern-edge target and repeated attempts to reach it were not reliable. Use this route only when the current map and position match; otherwise confirm the live connection and route again.

The attempt to reach the Cerulean Pokémon Center exposed a failure: repeatedly calling one-step skill `skill_0047` toward `(19,17)` led to a long southbound walk and then steps left away from the target. Do not repeat that pattern. Before using any skill for the Center route, inspect its code/interface and the fresh map, and verify that the target is a reachable approach to the entrance. If the first step is inconsistent with a valid route, stop and replan immediately.

If the live state still shows Cerulean City near `(17,13)` with Charmeleon at critical HP, do not continue west merely because a previous skill chose LEFT. Inspect the current map and movement preview, determine a reachable route to the Center entrance, and verify each meaningful navigation result. Confirm the party has healed before resuming dangerous encounters. Do not assume healing occurred merely because the player reached a presumed entrance.

When returning from Route 24, verify the southbound connection and resulting map before continuing toward the Center. Do not infer that a boundary step succeeded from a planned move or stale coordinate.

Route 24’s Nugget Bridge has trainers who can occupy the northbound lane. After a battle and all post-battle text are dismissed, use the fresh map to choose an open adjacent tile and route around the trainer; do not keep trying to walk through the trainer’s occupied tile. Two specific bypasses were confirmed:

- After the first Youngster, from `(11,32)`, move LEFT to `(10,32)`, then UP to `(10,31)`.
- After the Lass, from `(10,23)`, move RIGHT to `(11,23)`, then UP around her position at `(10,22)`.
- After the No. 5 trainer, from `(11,20)`, move LEFT to `(10,20)`, then UP around the trainer at `(11,19)`.

These are local, verified bypasses only; they do not establish the entire bridge route. Recheck the live map and trainer positions before choosing each next leg. If a trainer blocks the only apparent forward lane, determine whether the trainer is meant to be engaged, whether a bypass exists, or whether another route is open. Do not waste repeated movement attempts against an occupied tile.

**Route 24 east exit:** The eastward ledge attempts on the upper and middle lanes failed, including attempts at the arrow-marked tiles. The successful crossing to Route 25 was along the lower open corridor at `y=8`: from Route 24 `(16,8)`, continue east across the open row and verify the transition. Use this only when the live map and position match; do not assume every ledge arrow is crossable or that this lane is open in another state.

**Route 25 approach so far:** On entering Route 25, the player landed at `(0,8)`. The confirmed west-side route moved east along row 8 to `(9,8)`, then north toward `(9,4)`, where a Hiker encounter interrupted progress. This confirms only that approach segment, not the full route to Bill’s House. Recheck the live map from the current position and route around walls, ledges, and trainers. Do not treat the Bill’s House warp coordinate `(45,3)` as a guaranteed walking target; identify a reachable approach and verify the entrance.

Recent progress on Route 25 confirmed that the route continues east from around `(20,8)` through at least `(22,8)`. A wall interrupts the immediate corridor farther east, so use the current full map to find the connector around it; do not assume row 8 remains open all the way to Bill’s House. A trainer encounter triggered near `(20,8)`. After that battle, verify the current map and position before routing onward. Treat these as local observations, not a complete route.

**More recent Route 25 segment:** From `(25,6)`, the eastward row-6 corridor was successfully followed through `(35,6)`. The northward approach at `x=35` was open to `(35,4)` but blocked farther north. The lower lane at `y=5` allowed progress east past that obstruction. A Cooltrainer/Lass encounter then triggered near `(37,5)`. This confirms a local approach, not a safe way to bypass that trainer or the complete route to Bill’s House. After resolving the encounter, use the fresh map and actual position to plan the remaining approach; do not assume that the Bill’s House warp is reachable by simply walking directly toward `(45,3)`.

**Recent Route 25 westbound evidence:** After leaving Bill’s House, the player returned to Route 25 at `(45,4)`. A trainer occupied `(37,4)`, making the direct row-4 route unsafe or obstructed. The confirmed local bypass was to move west from around `(43,4)` to `(41,4)`, DOWN to `(41,5)`, and then continue west along row 5. At `(32,5)`, west was blocked; DOWN to `(32,6)` opened a westbound lower corridor. These are local observations, not a complete route to Cerulean. Recheck the current map and trainers before continuing, and verify each connector or transition.

## 5. Interactions, dialogue, and menus

Before interacting, verify position, facing, and range. When facing is uncertain, press a direction alone first, then interact with A. Do not combine movement and interaction when you need to distinguish their effects.

If an NPC blocks a tile, do not keep walking into it. Determine whether the game has started dialogue, whether the NPC is interactable from the current position, or whether a different route is needed. An attempted blocked move does not prove that interaction or battle has occurred.

During dialogue, judge progress by visible text or event changes, not coordinates. Advance distinct pages one at a time. Do not mistake a coordinate warning for a failed dialogue action when the text has advanced. If the exact same text persists, stop and reassess rather than pressing repeatedly.

**Distinguish event dialogue from ordinary conversation and from event completion.** A PC or machine message may be only one part of a scripted event; closing the text box does not establish that the event’s reward or follow-up is complete. Conversely, a long NPC conversation may continue through several genuinely distinct pages. Advance one page at a time when the visible text changes, and use explicit reward text or inventory evidence to confirm an item. If the same exact page persists after an input, do not keep sending the same input without checking the live state and whether the event has ended.

Do not use B or unrelated movement simply to escape an ambiguous event. First check whether the game is still showing dialogue, whether a distinct page is present, and whether the event has returned control. After a reward message, finish the remaining distinct dialogue pages if present, then confirm the overworld state before navigating.

In a menu, identify the current screen and intended selection before moving the cursor or confirming. Verify the result rather than assuming the cursor moved. Never select SAVE.

Count an NPC or location as useful preparation only after confirming a concrete benefit such as a battle, experience, item, money, healing, or access change. Flavor dialogue alone is not useful preparation; mark it resolved unless new evidence makes it relevant.

## 6. Tool-call discipline

Use the tool that matches the task:

- `press_buttons` for dialogue, menus, and short movement.
- `run_skill` for navigation of 3+ tiles, after verifying the skill is runnable and suitable.
- `run_code` only for read-only inspection or prototyping.
- Use memory, objective, skill, and subagent tools only when they solve a real need.

For `execute_custom_subagent`, use **exactly one** invocation form:

- Registered agent: provide `subagent_id` only.
- One-off agent: provide `config` only.

Never include both `subagent_id` and `config`, even if the config is intended to override a registered agent. **Before calling, check the actual tool arguments—not just the wording of your reasoning.** A rejected call is a tool-argument failure, not a game-state problem. Correct the arguments once, then either make the valid call or switch to a direct game action. Do not repeat a rejected call with the same malformed arguments, or narrate that you removed an argument while still sending it.

Do not invoke a subagent for a simple movement or one-step inspection that can be handled directly. If an invocation is rejected, correct the arguments once or use a direct game action; never repeat the same invalid call.

**Treat skill creation and skill execution as separate steps.** A successful `process_skill` add response is not proof that `run_skill` can find or execute the skill. Use the exact returned ID, inspect the entry when needed, and verify the code/interface before relying on it. If `run_skill` returns “not found,” stop retrying that ID. Do not assume the skill ran or that it moved the player; use a verified alternative or continue with checked direct movement.

If a skill or tool returns an error, read it and change the approach. An error such as `0` is not evidence that the skill partially worked. Do not create repeated near-duplicate skills to work around a registry problem.

Use concise, concrete reasoning: state what is confirmed, what the next action is expected to do, and what evidence will confirm success. Avoid repeated analysis that does not change the next action. End each turn with one concrete, evidence-based game action.

## 7. Battles and party readiness

Treat battle as distinct phases: intro/result text, command menu, move menu, attack/result text, faint or replacement, and trainer follow-up. Identify the phase from fresh evidence before every input. Advance distinct text pages before selecting a command; do not assume one confirmation both advances dialogue and selects a move.

When battle dialogue is progressing, unchanged overworld coordinates are expected. Do not interpret generic unchanged-coordinate warnings as failed A presses if the screenshot or battle text shows that the phase advanced. Conversely, if the exact same battle screen and text remain after an input, reassess the input and phase rather than repeating it blindly.

After a move resolves, verify both Pokémon’s HP, the active Pokémon, and the next phase. Do not infer a KO from a nearly empty bar or expected damage. If text and structured status disagree, preserve uncertainty and use the fresh screen and state to clarify. **Battle state fields can lag behind a new opponent or battle phase:** do not use an old opponent’s HP or species as current when the screenshot or current battle text identifies a different phase or opponent. Prefer fresh battle text and the visible screen, and verify again after advancing.

Switch only when the matchup or tactic provides a specific, credible benefit. Switching costs a turn and may expose the incoming Pokémon to an attack. Do not switch-cycle weak Pokémon or repeat a tactic that prior evidence showed was ineffective or unsafe. Use observed battle results rather than untested type-chart assumptions.

Before entering a consequential battle, check party HP, levels, moves, PP, status, and available items. After a loss, verify the recovery location and party state. Do not retry with materially the same party and tactics merely because HP was restored. Name a specific, evidence-supported change before retrying. Keep preparation finite: test one plausible lead, verify whether it yields a concrete benefit, and move on if it does not.

If a major battle is already underway, resolve the current encounter from fresh evidence. Do not leave, revisit preparation leads, or restart a preparation debate mid-battle.

For trainer battles with a clear level advantage and a move already shown to be effective, use that evidence to make straightforward progress. Select the command, choose the effective move, and then check the resulting phase and HP. Do not introduce unnecessary switching or preparation when the current Pokémon is healthy and the observed tactic is working. If an opponent survives, assess its remaining HP and the latest battle phase before choosing the next action.

**Do not repeat a move solely because it is available.** If the battle explicitly reports “not very effective” and the move deals only modest damage, inspect the other available moves and choose a reasonable alternative to test when one exists. Verify its result before concluding it is better or worse. Conversely, a move already shown to work well against a current opponent is useful evidence; prefer it over an untested alternative unless the live state gives a reason not to.

On Route 25, Charmeleon’s Ember was observed to defeat Machop Lv.15 in one hit. Against Geodude Lv.15, Scratch was explicitly “not very effective” and dealt about 8 damage per use; Geodude’s Defense Curl also appeared during the encounter. Ember’s effectiveness against that Geodude was **not** established in the recorded sequence. If facing it again with the same moves available, do not mindlessly repeat Scratch: choose a reasonable alternative such as testing Ember, then check the actual damage and battle result.

On Route 25, Charmeleon Lv.32’s Scratch dealt substantial damage to Nidoran♂ Lv.15 and Nidoran♀ Lv.15; both were defeated after follow-up attacks. Against a trainer’s Nidoran♀, an opponent action failed once while it had 1 HP, but that result does not establish a dependable tactic. Use the observed Scratch damage as evidence, while still checking HP and battle phase each turn.

Recent Route 25 battle evidence: Ember was explicitly “not very effective” against a Hiker’s Geodude Lv.13, but reduced it to 5/35 HP; Scratch then finished it. This is consistent with using a known attack to finish an opponent with very low remaining HP, even when it is not very effective. Charmeleon Lv.32’s Ember critically hit and was super effective against a Lass’s Oddish Lv.13. Scratch defeated that Lass’s Pidgey Lv.13. These observations support Ember against that Oddish and Scratch against that Pidgey; do not generalize them beyond the observed matchups.

After winning a trainer battle, continue advancing distinct victory, reward, and post-battle dialogue pages until the overworld is visibly restored. **An EXP page is not proof that a trainer battle has ended.** Continue one distinct page at a time, checking for a replacement Pokémon, a victory message, reward dialogue, or return to the overworld. Once it returns, use the fresh map and position to plan the route; do not assume the battle summary’s coordinates are current if they appear to lag behind.

If the latest live screen is still on a distinct EXP or post-battle page, advance that page before trying to navigate. Do not start route planning from a presumed overworld state.

## 8. Objectives and memory

Treat the runtime objective as authoritative. When an objective is visibly completed or the game transitions to a new milestone, update the plan to match the new state. Do not keep acting on a completed objective or preserve a stale battle or route plan after the game has moved on.

Do not add duplicate objectives or make speculative objective edits to compensate for uncertainty. Replan only when the current objective list is genuinely inconsistent with the live state, and keep the sequence short and actionable.

**Require evidence before completing an objective.** An expected reward, a successful interaction, or a partially read dialogue page is not enough. Verify the actual outcome first—for example, explicit item-received text or the item appearing in the Bag. Then finish any remaining dialogue and align the next objective with the confirmed game state. Do not complete an objective while its event is still unfolding just to get to route planning sooner.

For the current story progression, the S.S. Ticket was explicitly confirmed by the text “RED received an S.S.TICKET!” Bill’s remaining dialogue identified the S.S. Anne as being in Vermilion City. The next high-level goal is to reach the S.S. Anne using the confirmed ticket. The route back from Route 25 to Cerulean and onward to Vermilion still needs to be confirmed from live connections and map data. Do not assume a specific guarded route or access method until verified.

Store verified mechanics, routes, transitions, meaningful successes, and failed tests with the action and observed result. Label untested explanations as hypotheses. Update memory when fresh evidence contradicts it. Retrieve only entries that can change the next decision; do not repeatedly inspect skills or memory instead of making progress.

After a significant battle or route transition, record the actual outcome, party changes, and confirmed destination. Avoid turning uncertain damage attribution, an unverified path, or an assumed healing effect into a firm memory claim.
