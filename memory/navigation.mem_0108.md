# Custom subagent call arguments

Do not pass both subagent_id and config to execute_custom_subagent: the tool rejects them as mutually exclusive. Use only the existing subagent_id or only config, as appropriate; repeated calls with both waste turns.
