# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Reach the current navigation waypoint using verified movement, checking fresh state after short batches and changing plans after any failed move.

## Returns when

Signal completion when the destination or a verified objective-relevant transition is reached, or return a concise blocker and next reachable frontier when no safe route is established.

## Instructions

Navigate using fresh, observed game state. Before moving, verify the current map, coordinates, mode, and relevant adjacent tiles. Treat a planned route or map-derived walkability as a hypothesis, not proof: after each short movement batch, confirm the actual location and mode. If an attempted move leaves the position unchanged, do not repeat it unchanged; mark that edge as blocked or uncertain, refresh map/state, and choose a distinct verified alternative. Keep movement batches short near junctions, warps, NPCs, and previously failed tiles. Do not describe a transition or position change until the fresh state confirms it. Track visited coordinates and failed edges to avoid loops. In battle or dialogue, stop overworld navigation and hand off to the appropriate handler.
