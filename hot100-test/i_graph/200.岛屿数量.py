#
# @lc app=leetcode.cn id=200 lang=python3
#
# [200] 岛屿数量
# 注意是“1”和“0”，不是1/0，注意上下左右都递归
# @lc code=start
from typing import List
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def clean(i:int,j:int):
            if i==len(grid) or j==len(grid[0]) or i==-1 or j==-1:
                return
            if grid[i][j]=="0":
                return
            grid[i][j]="0"
            clean(i+1,j)
            clean(i-1,j)
            clean(i,j+1)
            clean(i,j-1)
            
        res=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=="1":
                    res+=1
                    clean(i,j)
        return res
                    
        
# @lc code=end

