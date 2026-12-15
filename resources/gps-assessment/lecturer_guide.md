# Lecturer guide — GPS Route Planner
## Suggested next class (180 minutes)
25 min mock exam; 15 min correction; 30 min graph concepts; 35 min Dijkstra walkthrough; 25 min Python dictionaries and heapq; 30 min guided lab; 20 min project briefing.
## Final class (180 minutes)
60 min real exam; 10 min break; 75 min demonstrations (adjust to class size); 35 min feedback and consolidation.
## Teach the concepts
1. Graph: locations are vertices, roads are edges. Undirected means both directions. Weight means distance or cost, not necessarily geographic distance.
2. Adjacency list: graph[A][B] = 4 means a road from A to B of length 4. Store both directions for two-way roads. Space O(V+E).
3. BFS explores by number of edges; it finds minimum-hop paths, not generally minimum weighted distance.
4. Dijkstra is greedy: settle the smallest tentative distance first. With non-negative weights, no later route can improve that settled distance.
5. Relaxation: if distance[u] + weight(u,v) < distance[v], update distance[v] and remember u as predecessor.
6. Priority queue: heapq returns the smallest (distance, location) pair. Push improvements and skip outdated entries.
7. Reconstruction: follow predecessors from destination to start, then reverse.
8. Complexity: this lazy heap implementation takes O((V+E) log(V+E)) time and O(V+E) auxiliary space in the worst case; for simple graphs the time is commonly expressed O((V+E) log V).
## Board example
Roads (km): A–B 4, A–C 2, C–B 1, B–D 5, C–D 8. E is isolated.
Start A: distances A=0, B=∞, C=∞, D=∞.
Settle A: B=4, C=2.
Settle C: B=3, D=10.
Settle B: D=8.
Settle D: finish. Route A → C → B → D, 8 km.
Ask students why the direct-looking A → C → D (10 km) loses.
## Guided lab
Run the lecturer demo, predict the output before running, change B–D from 5 to 10 in both directions, predict the new route, then test A to E.
## Defence questions
Why not use a stack? What happens with negative weights? What does the predecessor dictionary store? How do you handle a closed road? Why skip outdated heap entries?