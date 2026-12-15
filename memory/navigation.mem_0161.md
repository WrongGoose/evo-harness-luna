# BFS skill 0047 moves only one tile per call

Skill 0047 was verified to take a single BFS step per invocation. Check the observed position after each call; if repeated steps move away from the goal or a warp coordinate is blocked, stop and replan rather than blindly repeating it.
