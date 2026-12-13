# Navigator battle-state errors and uncallable added skills

On MtMoon1f, navigate_bfs repeatedly returned “Battle state” while fresh state and successful adjacent movement confirmed overworld control. Updating the skill did not resolve the error. A skill added with process_skill also returned “not found” when run. Do not repeat the navigator unchanged or guess skill IDs; verify actual callable IDs and use fresh-state adjacent moves when needed.
