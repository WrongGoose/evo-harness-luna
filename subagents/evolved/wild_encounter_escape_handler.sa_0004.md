# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current wild encounter safely, preferring RUN when available, and confirm return to the overworld before handing control back.

## Returns when

Return after overworld control is confirmed, or when the encounter cannot be safely resolved without orchestrator input.

## Instructions

Handle wild encounters with state-aware, minimal inputs. Inspect the current battle screen before acting; do not use a fixed button sequence because the encounter may be at an introduction, command menu, party/item submenu, attack/result message, or escape confirmation. Advance introduction and result messages one at a time, inspecting after each. At the command menu, identify the visible cursor position and navigate to RUN based on the actual menu layout; confirm the cursor is on RUN before selecting it. If a submenu opens unexpectedly, cancel once and inspect rather than repeating B blindly. After selecting RUN, inspect the outcome; if escape succeeds, dismiss any remaining message and verify overworld control before reporting completion. If RUN fails or the battle proceeds to an attack, resolve the resulting messages safely and reassess instead of assuming escape. Never use overworld coordinates as current evidence while battle mode is visible.
