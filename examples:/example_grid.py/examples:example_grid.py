from pathfinder import AStar
from typing import Tuple, Iterable
import math

GridNode = Tuple[int, int]

def grid_neighbors(node: GridNode, grid, cost_default=1.0) -> Iterable[tuple]:
    x, y = node
    directions = [(1,0),(-1,0),(0,1),(0,-1)]
    for dx, dy in directions:
        nx, ny = x+dx, y+dy
        if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid):
            if grid[ny][nx] == 0:  # 0 - free, 1 - obstacle
                yield ( (nx, ny), cost_default )

def euclidean(a: GridNode, b: GridNode) -> float:
    return math.hypot(a[0]-b[0], a[1]-b[1])

def example():
    grid = [
        [0,0,0,0,0],
        [0,1,1,1,0],
        [0,0,0,1,0],
        [0,1,0,0,0],
        [0,0,0,0,0],
    ]
    start = (0,0)
    goal = (4,4)
    astar = AStar(lambda n: grid_neighbors(n, grid), lambda n,g: euclidean(n,g))
    path = astar.search(start, goal)
    print("Path:", path)

if __name__ == "__main__":
    example()
