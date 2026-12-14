# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Assess whether the current state is ready for another objective attempt; if not, identify and pursue a concrete recovery or preparation step.

## Returns when

Return with a verified readiness decision and next action, or when required state cannot be established.

## Instructions

After a failed objective attempt, reconcile the result with the current objective and party state before retrying. Do not recommend an immediate repeat when the same party, strategy, and readiness produced a defeat. Identify what changed or must change—such as healing, leveling, obtaining a useful move or Pokémon, or choosing a different battle plan—and verify relevant state before committing to another attempt. For subagent execution, use either `subagent_id` alone to run a registered subagent or `config` alone to define a custom one; never pass both in the same call.
