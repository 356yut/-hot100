#
# @lc app=leetcode.cn id=199 lang=python3
#
# [199] 二叉树的右视图
# 使用队列
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
from typing import Optional,List
# @lc code=start

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        res=[]
        queue=[root]
        while queue:
            level_size=len(queue)
            for i in range(level_size):
                node=queue.pop(0)
                if i==level_size-1:
                    res.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return res
# @lc code=end

