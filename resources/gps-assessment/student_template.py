# Student starter: use non-negative road distances.
GRAPH = {"School":{"Park":3,"Library":7},"Park":{"School":3,"Library":2},"Library":{"School":7,"Park":2}}

def shortest_path(graph, start, end):
    # TODO: validate locations, initialize distances and a priority queue.
    # TODO: repeatedly select the cheapest known location and relax its edges.
    # TODO: reconstruct the route or report that no route exists.
    raise NotImplementedError

if __name__ == "__main__":
    start = input("Start: ")
    end = input("Destination: ")
    print(shortest_path(GRAPH, start, end))