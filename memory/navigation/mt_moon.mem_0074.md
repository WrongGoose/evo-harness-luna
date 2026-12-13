# Recover from wild battles interrupting Mt. Moon navigation

When a wild encounter interrupts Mt. Moon navigation, do not resume BFS until overworld control is visibly restored. The bundled skill_0004 escape routine is unreliable: it has opened party selection or selected FIGHT instead of escaping. Inspect the battle menu, move the cursor to RUN and confirm; after “Got away safely!”, dismiss the message, then recheck the overworld position before navigating.
