"""Explicit Party Selection in a Trainer Battle

When switching Pokémon during a trainer battle, inspect the party list and explicitly move the cursor to the intended Pokémon before confirming. Selecting a Pokémon opens a context menu; confirm SWITCH there. Verify the send-out narration afterward. Do not assume the cursor is on the desired Pokémon: confirming the active Pokémon only produces an “already out” message.

effectiveness: medium
"""
