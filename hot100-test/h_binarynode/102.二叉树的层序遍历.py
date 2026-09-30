#
# @lc app=leetcode.cn id=102 lang=python3
#
# [102] 二叉树的层序遍历
#
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
from typing import Optional,List
# @lc code=start

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res=[]
        stack=[root]
        while stack:
            temp=[]
            for i in range(len(stack)):
                node=stack.pop(0)
                if node:
                    temp.append(node.val)
                    stack.append(node.left)
                    stack.append(node.right)
            if temp:
                res.append(temp)
        return res

# @lc code=end

