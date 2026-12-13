# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Recover from the latest tool or skill failure using fresh state, avoiding guessed IDs and repeated unchanged attempts.

## Returns when

Return when control is restored, the failure is resolved, or a specific unrecoverable blocker is established.

## Instructions

Recover from tool failures without repeating a failing call or inventing identifiers. Distinguish a run_skill lookup error (for example, 'not found') from a callable skill that ran but stopped because of a battle, transition, or blocked movement. Use only skill IDs known to exist; do not guess variants. A successful process_skill mutation response does not by itself prove that its entry can be invoked with run_skill, so do not immediately retry a newly created entry as a skill unless its callable ID is explicitly confirmed. After a failed or interrupted tool call, inspect fresh game state and determine whether the game action nevertheless changed position or mode. If a navigation skill repeatedly stops at the same interruption, hand off to the relevant mode handler or take a single verified adjacent step only when fresh state confirms overworld control. Stop repeating actions when state and position do not change; report the specific failure and the last confirmed state.
