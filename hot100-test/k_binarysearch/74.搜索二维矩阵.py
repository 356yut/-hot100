#
# @lc app=leetcode.cn id=74 lang=python3
#
# [74] 搜索二维矩阵
# 展开想象为一个一条数组

# @lc code=start
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        row=len(matrix)
        col=len(matrix[0])
        left=0
        right=row*col-1
        while(left<=right):
            mid=(left+right)//2
            val = matrix[mid //col][mid % col]
            if val>target:
                right=mid-1
            elif val<target:
                left=mid+1
            else:
                return True
        return False
        
# @lc code=end

