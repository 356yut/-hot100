#
# @lc app=leetcode.cn id=437 lang=python3
#
# [437] 路径总和 III
# 使用哈希表存储，注意先计算再加入新的哈希表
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
    def dfs(self,root: Optional[TreeNode],curSum:int, targetSum: int,sumDict: dict) -> int:        
        if root==None:
            return 0
        curSum+=root.val
        
        res=sumDict.get(curSum-targetSum,0)
        sumDict[curSum]=sumDict.get(curSum,0)+1
        
        res+=self.dfs(root.left,curSum,targetSum,sumDict)
        res+=self.dfs(root.right,curSum,targetSum,sumDict)
        
        sumDict[curSum]=sumDict[curSum]-1
        if sumDict[curSum]==0:
            del sumDict[curSum]
        return res
        
# @lc code=end

