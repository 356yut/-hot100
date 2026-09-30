#
# @lc app=leetcode.cn id=98 lang=python3
#
# [98] 验证二叉搜索树
# 设置最大值和最小值
# Definition for a binary tree node.
import sys


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# @lc code=start


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        curMin = -sys.maxsize
        curMax = sys.maxsize
        return self.isValid(root, curMin, curMax)

    def isValid(self, root: TreeNode | None, curMin: int, curMax: int) -> bool:
        if not root:
            return True
        if root.val > curMin and root.val < curMax:
            return self.isValid(root.left, curMin, root.val) and self.isValid(root.right, root.val, curMax)
        return False
# @lc code=end
