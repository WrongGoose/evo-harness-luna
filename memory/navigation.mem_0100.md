# Reconcile Mt. Moon navigator position reports

After skill_0047, the outer State coordinates may still show the pre-action position while the skill result reports the attempted next tile. Treat the result position as tentative and confirm it against the next live map before issuing another move; do not repeat a direction solely because the outer coordinates appear unchanged.
