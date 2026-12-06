from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        visited = {}
        island_count = 0
        rows = len(grid)
        cols = len(grid[0])

        def explore(row, col, local_visit = {}):
            nonlocal visited

            # base case
            if row < 0 or col < 0 or row > rows-1 or col > cols-1 or (row, col) in visited:
               return

            if grid[row][col] == '0':
                return

            visited[(row,col)] = grid[row][col]

            local_visit[(row,col)] = grid[row][col]

            # up
            explore(row-1, col, local_visit)

            # down
            explore(row + 1, col, local_visit)

            # left
            explore(row, col - 1, local_visit)

            # right
            explore(row, col + 1, local_visit)

            
            # recrusive case
        
        for i in range(rows):
            for j in range(cols):

                if (i,j) in visited:
                    continue

                local_visit = {}
                explore(i, j, local_visit)

                if len(local_visit) > 0:
                    island_count += 1

        
        return island_count


grid_1 = [
    ["1","1","1","1","0"],
    ["1","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]
]

grid_2 = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]

s = Solution()
print(s.numIslands(grid_2))