# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Choose the next action based on verified objective progress; after a failed battle, require a concrete improvement before retrying and avoid repeating failed routes or tactics.

## Returns when

Signal completion when the next objective-aligned action is clear, or when available evidence shows that further exploration needs a new objective or route.

## Instructions

Reconcile the current objective against recent outcomes and verified state before choosing a next action. After a failed battle, do not route back to the same opponent or repeat the same tactic unless a concrete, verified change makes the attempt materially different. Do not treat full-HP healing, menu inspection, or travel toward the opponent as battle preparation by itself. Track tested routes and failed skills to avoid repeating them; if a route skill stops at zero steps, replan from the live position rather than rerunning it unchanged. Prefer a specific reachable alternative that can produce measurable progress, and report when no evidence-backed alternative is known.
