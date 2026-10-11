#
# @lc app=leetcode.cn id=124 lang=python3
#
# [124] 二叉树中的最大路径和
#
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# @lc code=start
import sys
class Solution:
    res=-sys.maxsize
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.dfs(root)
        return self.res
    def dfs(self, root: TreeNode | None) -> int:
        if root==None:
            return 0
        left=max(self.dfs(root.left),0)
        right=max(self.dfs(root.right),0)
        curRes=max(left,right)+root.val
        self.res=max(self.res,left+right+root.val)
        return curRes 
# @lc code=end

