import heapq

GRAPH = {"A":{"B":4,"C":2},"B":{"A":4,"C":1,"D":5},"C":{"A":2,"B":1,"D":8},"D":{"B":5,"C":8},"E":{}}

def shortest_path(graph, start, end):
    if start not in graph or end not in graph:
        raise ValueError("Unknown location")
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    previous = {}
    queue = [(0, start)]
    while queue:
        cost, node = heapq.heappop(queue)
        if cost != distances[node]:
            continue
        if node == end:
            path = [end]
            while path[-1] != start:
                path.append(previous[path[-1]])
            return path[::-1], cost
        for neighbor, weight in graph[node].items():
            candidate = cost + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(queue, (candidate, neighbor))
    return [], float("inf")

if __name__ == "__main__":
    print(shortest_path(GRAPH, "A", "D"))