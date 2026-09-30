#
# @lc app=leetcode.cn id=230 lang=python3
#
# [230] 二叉搜索树中第 K 小的元素
# 中序遍历，全局变量记录数量和结果
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
from typing import Optional
# @lc code=start

class Solution:
    count=0
    res=0
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int: 
        self.Search(root,k)
        return self.res
    def Search(self, root: Optional[TreeNode], k: int): 
        if not root:return
        self.Search(root.left,k)
        self.count+=1
        if k==self.count:
            self.res=root.val
            return
        self.Search(root.right,k)

        
# @lc code=end

