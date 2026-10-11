#
# @lc app=leetcode.cn id=437 lang=python3
#
# [437] 路径总和 III
#
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# @lc code=start
from typing import Optional
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        if root==None:
            return 0
        sumDict={}
        sumDict[0]=1
        return self.dfs(root,0,targetSum,sumDict)
    def dfs(self,root: Optional[TreeNode], targetSum: int,sumDict: dict) -> int:        
        
        
# @lc code=end

