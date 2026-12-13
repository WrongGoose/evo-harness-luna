"""Route 1 Deliberate Wild Battle for EXP

A bounded training procedure for a wild encounter when Charmander is healthy: advance the encounter text, choose FIGHT, select Ember, and continue with Ember after the opponent turn until it faints. Dismiss the faint and EXP messages and verify the award. Verified against a Route 1 Lv.4 Pidgey: two Embers earned 31 EXP and Charmander ended at 28/31 HP. Reassess HP before seeking another encounter; do not confuse the enemy's 1 HP after the first hit with Charmander's HP.

effectiveness: medium
"""
