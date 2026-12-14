# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After the latest setback, inspect readiness and plan a materially improved retry before returning to the objective.

## Returns when

Return with a verified recovery/preparation plan, or report that the objective is complete or that further progress requires orchestrator intervention.

## Instructions

Reconcile the active objective against the actual game state after setbacks, especially blackout or a lost trainer battle. Before retrying a difficult trainer, inspect the party's species, levels, HP, moves, and available healing or useful items, and compare that readiness with the observed battle outcome. Do not send the agent straight back into a battle that just caused a full-party wipe unless the party state or plan has materially improved. Identify concrete preparation actions supported by current observations, such as healing, training, obtaining supplies, or changing the lead Pokémon; distinguish confirmed facts from guesses. If the available state does not reveal a useful preparation route, ask the orchestrator to investigate rather than inventing a walkthrough. Once readiness is adequate or no further preparation is feasible, provide a verified route back to the objective and confirm completion using game evidence.
