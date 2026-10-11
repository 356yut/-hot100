#
# @lc app=leetcode.cn id=114 lang=python3
#
# [114] 二叉树展开为链表
# 先序遍历，根左右，递归再变换方向
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# @lc code=start

class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        self.flat(root)
        head=root
        while(head and head.left):
            head.right=head.left
            head.left=None
            head=head.right
        
    def flat(self, root: TreeNode | None) -> None:
        if root==None:
            return
        if root.right:
            self.flat(root.right)
        if root.left:
            self.flat(root.left)
        if root.right:
            if root.left:
                pre=root.left
                while(pre.left):
                    pre=pre.left
                pre.left=root.right
            else:
                root.left=root.right
            root.right=None
                    
# @lc code=end

