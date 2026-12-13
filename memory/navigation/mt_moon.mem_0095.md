# Avoid target oscillation when exploring Mt. Moon

navigate_bfs completes one step at a time. After each step, use the fresh position and keep one reachable target until reaching it or encountering a transition/interruption; do not alternate between known connectors such as B1F (5,5) and (21,17). A confirmed return connector is not progress toward the far exit—record its result and choose a genuinely untested route.
