"""Live-Grid BFS Warp Reachability Audit

Warp reachability audits should distinguish ordinary walkable tiles, NPC-blocked tiles, and actual warp transitions. Treat candidate reachability as provisional and verify the route incrementally; this trajectory's BFS assumptions led to an unproductive detour.

effectiveness: low
"""
