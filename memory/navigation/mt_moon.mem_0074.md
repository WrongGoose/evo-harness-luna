# Recover from wild battles interrupting Mt. Moon navigation

On Mt. Moon B1F, navigate_bfs may report “battle interrupted” while the game is visibly in the overworld. Do not repeatedly retry the same BFS; controlled single-tile presses successfully traversed the corridor at x=24 from y=17 through y=27, then reached the lower row at y=27. Recheck the live state after each interruption and continue manually if there is no active battle.
