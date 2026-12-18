#
# @lc app=leetcode.cn id=739 lang=python3
#
# [739] 每日温度
#

# @lc code=start
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack=[]
        n=len(temperatures)
        res=[0]*n
        for i,cur_temp in enumerate(temperatures):
            while stack and cur_temp>temperatures[stack[-1]]:
                j=stack.pop()
                res[j]=i-j
            stack.append(i)
        return res
# @lc code=end

