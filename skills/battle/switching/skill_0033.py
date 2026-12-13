"""Explicit Party Selection in a Trainer Battle

Battle party selection needs explicit cursor and active-Pokémon verification. In the observed fight, the agent initially selected the already-active Pidgey and received an “already out” message before navigating to Charmeleon. Confirm the highlighted party member and whether it is already active before choosing SWITCH; cancel and reselect if the prompt does not match.

effectiveness: low
"""
