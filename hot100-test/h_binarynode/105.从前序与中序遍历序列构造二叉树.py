#
# @lc app=leetcode.cn id=105 lang=python3
#
# [105] 从前序与中序遍历序列构造二叉树
#
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# @lc code=start

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if len(inorder)==0:
            return None
        root=TreeNode(preorder[0])
        rootId=0
        for i in range(len(inorder)):
            if inorder[i]==preorder[0]:
                rootId=i
        root.left=self.buildTree(preorder[1:rootId+1],inorder[:rootId])
        root.right=self.buildTree(preorder[rootId+1:],inorder[rootId+1:])
        return root
               
# @lc code=end

