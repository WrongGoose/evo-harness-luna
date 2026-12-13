# Eastern landing reachability check

From the eastern B1F landing at (25,9), the current grid allows movement to (25,10), but navigate_bfs reported no path from there to (21,17) or (25,15). Do not repeatedly retry those targets from this component; use the known return warp at (25,9) and investigate another entrance. Treat this as a current-grid result, not proof that the whole floor is disconnected.
