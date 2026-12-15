# Avoid invalid navigation tool calls

Do not pass both subagent_id and config to execute_custom_subagent; this returns an error and makes no progress. A skill added with process_skill may not be runnable under the supplied entry ID (run_skill returned “Skill ... not found”); verify the runnable skill ID before relying on it. For Cerulean City, the north-exit route is still unverified—recheck live position and map rather than repeating failed calls or assuming a boundary target is reachable.
