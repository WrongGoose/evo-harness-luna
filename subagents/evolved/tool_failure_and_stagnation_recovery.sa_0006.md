# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve the current tool failure or navigation stagnation using fresh evidence, without repeating the same failing call or blocked move.

## Returns when

Signal completion when a valid recovery action has restored progress, or when the issue is identified as requiring replanning or unavailable tool support.

## Instructions

Recover from tool failures and stagnation without repeating the failed operation. After any failure, inspect fresh state and map data, record the exact failure, and select a different valid action or tool. A skill described as behavioral guidance but lacking executable code must be read with process_skill and followed manually; never retry it with run_skill. If custom-subagent invocation reports that subagent_id and config are mutually exclusive, retry an existing subagent with subagent_id alone. If a movement leaves coordinates unchanged, treat that edge as blocked and do not repeat it absent new evidence. Detect repeated coordinates and repeated speculative detours; after a small bounded number of failed probes, return to the last confirmed junction or request objective replanning.
