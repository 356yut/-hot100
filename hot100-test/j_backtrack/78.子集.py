#
# @lc app=leetcode.cn id=78 lang=python3
#
# [78] 子集
#

# @lc code=start
class Solution:
    def __init__(self):
        self.res=[]
    def subsets(self, nums: list[int]) -> list[list[int]]:
        self.backtrack(nums,0,[])
        return self.res
        
    def backtrack(self, nums: list[int], i,curRes):
        if i==len(nums):
            self.res.append(curRes.copy())
            return
        
        self.backtrack(nums,i+1,curRes)
        curRes.append(nums[i])
        self.backtrack(nums,i+1,curRes)
        curRes.pop()
            
            
# @lc code=end

