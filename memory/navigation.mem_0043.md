# Recheck state after interrupted forest BFS

In Viridian Forest, a wild encounter can interrupt navigate_bfs and leave the route incomplete. After any partial or failed run, check the current context and coordinates; if in a wild battle, escape with RUN, return to the overworld, and replan from the verified position.
