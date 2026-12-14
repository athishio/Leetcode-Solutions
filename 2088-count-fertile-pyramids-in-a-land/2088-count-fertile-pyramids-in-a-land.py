from typing import List
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count_upright(g: List[List[int]]) -> int:
            m, n = len(g), len(g[0])
            prev = g[-1][:]
            total = 0
            for r in range(m - 2, -1, -1):
                curr = g[r][:]
                for c in range(1, n - 1):
                    if g[r][c] == 1:
                        curr[c] = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                        total += curr[c] - 1
                prev = curr
            return total
        return count_upright(grid) + count_upright(grid[::-1])