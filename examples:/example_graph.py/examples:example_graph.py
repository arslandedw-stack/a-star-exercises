from pathfinder import AStar

graph = {
    "S": [("A", 1), ("G", 10)],
    "A": [("C", 1), ("B", 2)],
    "B": [],
    "C": [("G", 4), ("D", 3)],
    "D": [],
    "G": []
}

heuristic = {
    "S": 5,
    "A": 3,
    "B": 4,
    "C": 2,
    "D": 6,
    "G": 0
}

def neighbors(node):
    return graph.get(node, [])

def h(n, g):
    return heuristic.get(n, 0)

def main():
    astar = AStar(neighbors, h)
    path = astar.search("S", "G")
    print("Found path:", path)

if __name__ == "__main__":
    main()
