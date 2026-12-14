#
# @lc app=leetcode.cn id=35 lang=python3
#
# [35] 搜索插入位置
# right-1，left+1

# @lc code=start
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        right=len(nums)-1
        left=0
        while(left<right):
            mid=(left+right)//2+1
            if nums[mid]>target:
                right=mid-1
            else:
                left=mid
        if nums[left]>target:
            if left==0:
                return 0
            return left-1
        elif nums[left]<target:
            return left+1
        else:
            return left 
# @lc code=end

# 另一种写法：闭区间 left <= right
# 等价于 lower_bound：找第一个 >= target 的位置，就是插入位置
class Solution2:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid          # 找到了，直接返回
            elif nums[mid] < target:
                left = mid + 1      # 答案在右半区
            else:
                right = mid - 1     # 答案在左半区
        # 循环结束：right = left - 1，nums[right] < target <= nums[left]
        return left                 # left 就是插入位置

