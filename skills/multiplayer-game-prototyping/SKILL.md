---
name: multiplayer-game-prototyping
description: Use when a game project needs a realtime multiplayer prototype, networking architecture, synchronization, spectator mode or game performance optimization.
---

# Multiplayer game production

Start with a playable vertical slice and target hardware. Preserve a working single-player mode where useful. Do not add multiplayer to an unrelated game without a request. Use the engine/framework already chosen by the user.

## Realtime networking

For realtime web games, use WebSocket or the engine's established networking library for a persistent link. An authoritative server validates movement, events, scoring and collisions; never trust client score or position by default. Client-side prediction with reconciliation keeps input responsive, interpolation smooths other players, clock synchronization aligns shared events, and narrowly scoped lag compensation reconciles time-sensitive game events. Implement private rooms or matchmaking, a connection lifecycle, reconnect/disconnect behavior, and spectator mode only if appropriate. Separate player identities and messages, prevent duplicate scoring, and do not expose services publicly until authorized.

## Performance

Use profiler measurements before optimizing. Apply frustum and occlusion culling, LODs, instancing, baked lighting, pooling, texture budgets and selective collision/AI updates based on bottlenecks. Keep GPU and frame-time limits explicit, especially mobile/Web, XR and low-memory consumer GPUs.

## Tests

Use isolated local instances with at least two clients; test latency/jitter, disconnect/rejoin, late joins, authority verification and input reconciliation. Record actual FPS and network round-trip data in the test report, and verify playability, not just builds. For XR preserve comfort, interaction affordances, headset frame budgets and local-only testing until a headset session succeeds. Do not claim full multiplayer or headset validation if only editor play was tested.

Optional game-design web tools are not mandatory dependencies; verify current terms before using accounts, uploads or billing.
