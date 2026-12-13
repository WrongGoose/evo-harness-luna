# Do not treat added memory entries as callable skills

A successful process_skill add only confirms that a memory entry was stored; it does not register a run_skill executable. In this trajectory, several newly added or guessed IDs returned “Skill not found.” Use a run_skill ID that is already known to work, such as navigate_bfs, rather than repeatedly inventing IDs.
