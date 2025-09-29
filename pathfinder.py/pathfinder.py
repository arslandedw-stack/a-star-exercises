from heapq import heappush, heappop
from typing import Dict, Tuple, List, Iterable, Callable, Optional, Set

Node = Tuple[int, ...]  # generic node (tuple of ints) or any hashable object
Cost = float

class AStar:
    def __init__(
        self,
        neighbors_fn: Callable[[Node], Iterable[Tuple[Node, Cost]]],
        heuristic_fn: Callable[[Node, Node], Cost]
    ):
        self.neighbors = neighbors_fn
        self.heuristic = heuristic_fn

    def search(self, start: Node, goal: Node) -> Optional[List[Node]]:
        open_heap = []
        g_score: Dict[Node, Cost] = {start: 0.0}
        parent: Dict[Node, Node] = {}
        closed: Set[Node] = set()

        start_h = self.heuristic(start, goal)
        heappush(open_heap, (start_h, 0.0, start))

        while open_heap:
            f, g, current = heappop(open_heap)
            if current in closed:
                continue
            if current == goal:
                return self._reconstruct_path(parent, current)
            closed.add(current)

            for neighbor, move_cost in self.neighbors(current):
                tentative_g = g_score[current] + move_cost
                if neighbor in closed and tentative_g >= g_score.get(neighbor, float('inf')):
                    continue
                if tentative_g < g_score.get(neighbor, float('inf')):
                    parent[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score = tentative_g + self.heuristic(neighbor, goal)
                    heappush(open_heap, (f_score, tentative_g, neighbor))
        return None

    @staticmethod
    def _reconstruct_path(parent: Dict[Node, Node], node: Node) -> List[Node]:
        path = [node]
        while node in parent:
            node = parent[node]
            path.append(node)
        path.reverse()
        return path
