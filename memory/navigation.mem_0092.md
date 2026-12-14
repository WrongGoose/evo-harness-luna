# Navigator battle-state errors and uncallable added skills

Tool-call cautions confirmed during Mt. Moon navigation: a successful process_skill read/add does not guarantee the returned ID is callable with run_skill; several newly added or read IDs returned “Skill not found.” The registered skill_0047 did run successfully and returned a single planned movement, so verify fresh state after each step. execute_custom_subagent rejects calls that include both subagent_id and config; do not retry that argument combination.
