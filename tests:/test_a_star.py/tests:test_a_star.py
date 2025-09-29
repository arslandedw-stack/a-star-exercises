from pathfinder import AStar

def test_simple_graph():
    graph = {
        "S": [("A", 1), ("G", 5)],
        "A": [("G", 1)],
        "G": []
    }
    def neigh(n):
        return graph.get(n, [])
    def h(n,g):
        return 0
    astar = AStar(neigh, h)
    path = astar.search("S", "G")
    assert path == ["S","A","G"]
