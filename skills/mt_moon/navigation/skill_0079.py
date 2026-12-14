"""Mt. Moon B2F Live BFS Connector Navigator

Live-grid BFS connector navigation needs strict validation: account for NPC blockers and warp semantics, verify the first movement against fresh state, and replan immediately after a blocked move. Do not treat a computed route or connector as confirmed progress until reached.

effectiveness: low
"""
