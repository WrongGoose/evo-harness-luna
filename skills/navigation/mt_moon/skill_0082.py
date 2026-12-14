"""Mt. Moon Live BFS Warp Step with Progress Check

Take one BFS-guided step toward a warp, then inspect fresh game state and confirm displacement. If the move is blocked or an encounter/dialogue interrupts navigation, stop and replan from the resulting state rather than repeating the same input or continuing on a stale route.

effectiveness: medium
"""
