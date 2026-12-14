# Skill execution failures

Tool-call cautions: A successful process_skill read retrieves an entry but does not guarantee it is runnable; run_skill returned “not found” for live_bfs_route_three and b2f_to_b1f_warp21_17_nav. Do not retry these as runnable unless they are registered. execute_custom_subagent rejects calls that include both subagent_id and config; repeated calls in that form fail. Use a supported invocation schema or navigate manually.
