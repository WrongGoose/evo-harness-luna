# Avoid repeating rejected subagent and non-executable skill calls

Custom subagent calls that include both subagent_id and config are rejected as mutually exclusive; do not repeat that invocation unchanged. Skills described as behavioral-only, or added without executable code, cannot be run with run_skill; read their guidance and navigate manually instead.
