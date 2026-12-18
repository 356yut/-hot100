#
# @lc app=leetcode.cn id=84 lang=python3
#
# [84] 柱状图中最大的矩形
# 创建一个单调递增的栈，如果减少就开始弹出

# @lc code=start
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        res=0
        heights=[0]+heights+[0]
        stack=[0]
        for i,h in enumerate(heights):
            while stack and h<heights[stack[-1]]:
                height=heights[stack.pop()]
                width=i-stack[-1]-1
                res=max(res,width*height)
            stack.append(i)
        return res
# @lc code=end


class Solution2:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights=[0]+heights+[0]
        n=len(heights)
        stack=[]
        res=0
        for i in range(n):
            while stack and heights[i]<heights[stack[-1]]:
                h=heights[stack.pop()]
                w=i-stack[-1]-1
                res=max(res,h*w)
            stack.append(i)
        return res

