# Mt. Moon BFS and floor-transition caution

Mt. Moon navigation caution: use the existing `navigate_bfs` skill rather than guessed skill IDs. It may report “Battle interrupted navigation” even when the overworld is visible, and can lose live map/position data after partial progress. Verify state after each call; if an encounter starts, resolve or flee before continuing, and use short manual moves on confirmed walkable tiles when needed.
