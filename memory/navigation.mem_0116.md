# Custom subagent arguments are mutually exclusive

When calling execute_custom_subagent, provide either subagent_id or config, not both. Supplying both repeatedly returns the error "'subagent_id' and 'config' are mutually exclusive."
