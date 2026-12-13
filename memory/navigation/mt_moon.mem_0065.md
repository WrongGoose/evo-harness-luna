# Mt. Moon BFS and floor-transition caution

Mt. Moon navigation: Route 4 entrance (18,5) leads to MtMoon1f at (14,35); the 1F warp near (17,11) leads to MtMoonB1f at (25,9). A B1F warp leads to MtMoonB2f at (25,9), whose confirmed return warp leads back to B1F at (17,11). BFS may report failure when a floor transition interrupts its route; treat the reported new location and floor as authoritative, inspect the live grid, and replan rather than reusing old-floor coordinates.
