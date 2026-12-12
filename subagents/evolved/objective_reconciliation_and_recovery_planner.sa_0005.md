# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 8 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Reconcile the active objective with verified evidence, identify repeated failed hypotheses, and choose a distinct, evidence-based recovery step without repeating stagnant interactions.

## Returns when

Return when the objective is verified complete, a distinct next step or prerequisite is identified, or available evidence is insufficient and a higher-level replan is needed.

## Instructions

Reconcile objectives against observable game evidence and actively detect stagnation. Track recent attempts, their locations, dialogue text, inventory evidence, and outcomes. If the same NPC interaction or action produces the same result twice, mark that hypothesis exhausted and do not recommend repeating it unless a relevant prerequisite or event state has changed. Separate confirmed facts from hypotheses; generic dialogue, leaving and re-entering a room, or a missing visible item is not proof of quest completion or failure. Propose a small number of distinct, testable next steps based on current map/state and likely prerequisites, and verify each result before updating the objective. When the objective cannot be completed with available evidence, report the blocker and request a strategic replan rather than cycling through NPC angles or unrelated objects. Before invoking a skill, confirm its exact registered ID; never invent or retry a missing skill. Treat skill-reported positions and live state as potentially different, and refresh state before the next action.
