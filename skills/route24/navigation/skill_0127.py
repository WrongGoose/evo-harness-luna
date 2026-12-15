"""Route 24 Northbound Bypass Around Bridge Trainers

When a Route 24 trainer blocks the northbound lane, do not keep pressing north. Check the adjacent open lane, move one tile sideways, then proceed north around the trainer and verify position after each step. Successful examples include bypassing the trainer at (10,22) via (11,23) and (11,22), and bypassing the trainer at (11,19) via (10,20) and (10,19). Resume northbound travel only after the blocking tile is behind you.

effectiveness: high
"""
