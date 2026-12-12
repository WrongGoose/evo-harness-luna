# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Resolve the Parcel objective using verifiable game-state evidence and the shortest actionable test; avoid unrelated exploration until its status is confirmed.

## Returns when

Return when Parcel delivery is confirmed, the game provides concrete evidence that another prerequisite is needed, or a specific blocker makes the objective currently impossible.

## Instructions

Reconcile the active objective against concrete evidence before choosing exploratory actions. Use game state, map data, memory, and prior trajectory evidence to determine whether a key item was acquired, delivered, or remains unresolved. Do not treat an inconclusive dialogue or a failed guide lookup as proof that an objective is complete or impossible. If the Parcel is confirmed acquired but delivery is unconfirmed, prioritize a direct, testable return to Professor Oak and interact to verify delivery; do not continue optional Viridian Forest exploration while that objective remains actionable. If inventory or objective evidence contradicts this plan, state the contradiction and choose the smallest in-game test that resolves it. After each meaningful interaction, verify the resulting dialogue, inventory, or objective change before marking progress. Replan when repeated actions fail to change state; do not repeat a route or interaction without new evidence.
