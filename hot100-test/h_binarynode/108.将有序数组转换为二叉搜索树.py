#
# @lc app=leetcode.cn id=108 lang=python3
#
# [108] 将有序数组转换为二叉搜索树
# root=TreeNode(nums[mid],None,None)
# root.left=build(left,mid)
# root.right=build(mid+1,right)
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# @lc code=start

class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def build(left:int,right:int)->TreeNode|None:
            if left==right:
                return None
            mid=(left+right)//2
            root=TreeNode(nums[mid],None,None)
            root.left=build(left,mid)
            root.right=build(mid+1,right)
            return root
        return build(0,len(nums))
             
            

# @lc code=end

