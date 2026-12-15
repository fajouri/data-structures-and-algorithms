# GPS Route Planner — Research & Implementation Assessment
## Your mission
Build a simplified GPS in Python using Dijkstra's algorithm. Use a fictional town, game world or campus with at least 8 locations and 12 two-way roads, each with a non-negative distance in kilometres. No real GPS or map API is required.
## Requirements
Represent the network as an adjacency list (dictionary of dictionaries). Accept a start and destination, validate them, calculate the shortest route, display the ordered locations and total distance, and handle unreachable destinations. Implement Dijkstra yourself; Python heapq is allowed, but ready-made shortest-path functions are not.
## Research
Explain vertices, edges, weights, adjacency lists, greedy choice, priority queues, relaxation, path reconstruction and why Dijkstra requires non-negative weights. Compare BFS for equal-weight roads with Dijkstra for weighted roads. Discuss time and space complexity.
## Deliverables
Submit your Python source, a diagram of your own network, a 1–2 page report with sources and a test table, and a 3–5 minute live demonstration. Include at least five tests: indirect route beats direct road, normal route, same start/end, unknown location, and unreachable destination (use a disconnected test graph if needed). State expected and actual results. Cite any AI assistance and be ready to explain every line.
## Marking (100 points)
- Research and understanding: 25 (definitions 10, algorithm explanation 10, sources 5).
- Implementation: 35 (graph 10, Dijkstra 15, route and input handling 10).
- Testing and complexity: 20 (tests 12, complexity 8).
- Presentation and defence: 20 (demo 10, answers and explanation 10).
Suggested effort: 3–5 hours between classes. Individual work by default.
## Extension (optional)
Add travel-time weights, road closures, or a visual map. Explain how changing weights changes the best route.