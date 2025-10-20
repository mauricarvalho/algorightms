from collections import deque
from typing import Optional, List

class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        neighbors = self.build_neighbor_map(image)
        self.bfs(neighbors,image,sr,sc,color)
        return image

    def bfs(self,neighbors,image,sr,sc,color):
        q = deque()
        visited = set({})

        q.append((sr,sc))
        org_color = image[sr][sc]

        while len(q) > 0:
            r, c = q.pop()                  # ← Use the current node
            image[r][c] = color             # ← Color the current cell
            visited.add((r, c))             # ← Mark this cell visited
            
            for n in neighbors[(r, c)]:     # ← Look at this node’s neighbors
                if n not in visited and image[n[0]][n[1]] == org_color:
                    q.append(n)

    def build_neighbor_map(self,matrix):
        """
        Build a map (dictionary) of valid neighbors for every cell in a 2D matrix.

        Args:
            matrix (list[list[int]]): 2D grid or matrix.

        Returns:
            dict[tuple[int, int], list[tuple[int, int]]]: 
            Mapping of each cell -> list of valid neighbor coordinates.
        """
        rows = len(matrix)
        cols = len(matrix[0])

        # 8 possible directions (includes diagonals)
        directions = [
                     (-1,0),
            (0,-1),          (0, 1),
                      (1, 0)
        ]

        neighbors = {}

        for r in range(rows):
            for c in range(cols):
                cell_neighbors = []
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        cell_neighbors.append((nr, nc))
                neighbors[(r, c)] = cell_neighbors

        return neighbors

