# Custom subagent arguments are mutually exclusive

When calling execute_custom_subagent, do not provide both subagent_id and config; the tool rejects them as mutually exclusive. Choose the saved subagent ID or a config-based invocation, and do not repeat the same invalid call.
