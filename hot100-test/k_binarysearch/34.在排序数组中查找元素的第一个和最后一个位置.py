#
# @lc app=leetcode.cn id=34 lang=python3
#
# [34] 在排序数组中查找元素的第一个和最后一个位置
#

# @lc code=start
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left=self.binarySearch(nums,target-0.5)
        right=self.binarySearch(nums,target+0.5)
        if right==0 or nums[right-1]!=target:
            return [-1,-1]
        return [left,right-1]
    def binarySearch(self, nums, target):
        i,j=0,len(nums)-1
        while(i<=j):
            mid=(i+j)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                j=mid-1
            else:
                i=mid+1
        return i
        
# @lc code=end

