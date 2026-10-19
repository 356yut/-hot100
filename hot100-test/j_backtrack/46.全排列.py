#
# @lc app=leetcode.cn id=46 lang=python3
# 有一个path记录当前的，一个used记录结果
# [46] 全排列
#

# @lc code=start
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        path = []
        used = [False] * len(nums)

        self.backtrack(nums, used, path, res)
        return res

    def backtrack(self,nums: list[int],used: list[bool],path: list[int],res: list[list[int]]):
        if len(path) == len(nums):
            res.append(path.copy())
            return

        for i in range(len(nums)):
            if used[i]:
                continue
            path.append(nums[i])
            used[i] = True
            self.backtrack(nums, used, path, res)
            used[i] = False
            path.pop()
# @lc code=end

