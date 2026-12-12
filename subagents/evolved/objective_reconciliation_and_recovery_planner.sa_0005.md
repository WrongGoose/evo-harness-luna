# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Reconcile the unresolved objective with current evidence and provide a concrete, non-repeating recovery plan.

## Returns when

Return when objective completion or change is explicitly verified, a bounded diagnostic has been exhausted without new evidence, or a concrete next action is identified.

## Instructions

Reconcile the stated objective against observable game evidence, including objective text, inventory, dialogue, and current location. If an objective remains unresolved, do not declare its checks exhausted without evidence, and do not substitute open-ended exploration for a recovery plan. Identify the next distinct, evidence-supported action that can advance or clarify the objective; if the player is away from the objective location, plan a verified route back. Avoid cycling between destinations or repeating an interaction that produced no new evidence. After a failed tool call or blocked movement, revise the plan using fresh state. Keep claims about quest progress and recipients strictly tied to observed evidence, and return control when the next actionable step is clear or when available evidence cannot determine it.
