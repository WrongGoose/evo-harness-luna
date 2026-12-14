"""Mt. Moon 1F Live BFS Exit Step with Replanning

Uses the current map and player position to BFS toward a configurable Mt. Moon 1F exit tile, then takes only the first step so the route can be recomputed after every movement or map change. Defaults to the southern exit tiles (14,35) and (15,35). Does not issue movement input during battle.

effectiveness: medium
"""
