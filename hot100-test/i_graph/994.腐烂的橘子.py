#
# @lc app=leetcode.cn id=994 lang=python3
#
# [994] 腐烂的橘子
# 注意检查i和j的循环起始
from typing import List
# @lc code=start

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh, rotten = set(), set()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh.add((i, j))
                elif grid[i][j] == 2:
                    rotten.add((i, j))

        if not fresh:
            return 0

        minutes = 0
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))

        while fresh:
            minutes += 1
            new_rotten = set()
            for i, j in rotten:
                for di, dj in dirs:
                    ni, nj = i + di, j + dj
                    if (ni, nj) in fresh:
                        fresh.remove((ni, nj))
                        new_rotten.add((ni, nj))
            if not new_rotten:
                return -1
            rotten = new_rotten
        return minutes

                
# @lc code=end

