# Recover from wild battles interrupting Mt. Moon navigation

When using `navigate_bfs`, a “Battle interrupted navigation” result may appear even when no battle is active, and the player may have moved despite `steps_completed: 0`. Refresh the live state and replan from the actual coordinates instead of repeating the route from the stale start. Prefer the verified `navigate_bfs` skill over guessed Mt. Moon skill IDs that return not found.
