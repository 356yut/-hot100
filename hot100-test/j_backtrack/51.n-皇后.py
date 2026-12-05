#
# @lc app=leetcode.cn id=51 lang=python3
#
# [51] N 皇后
#

# @lc code=start
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res=[]
        usedCol=[False]*n
        usedLeft=[False]*(2*n)
        usedRight=[False]*(2*n)
        curRes=[['.']*n for _ in range(n)]
    
        def backtrack(curRes,row):
            if row==n:
                temp=[]
                for i in range(n):
                    temp2=''
                    for j in range(n):
                        temp2+=curRes[i][j]
                    temp.append(temp2)
                res.append(temp)
                return
            for col in range(n):
                leftIndex=row-col+n
                rightIndex=row+col
                if usedCol[col] or usedRight[rightIndex] or usedLeft[leftIndex]:
                    continue
                usedCol[col]=True
                usedRight[rightIndex]=True
                usedLeft[leftIndex]=True
                curRes[row][col]='Q'
                backtrack(curRes,row+1)
                curRes[row][col]='.'
                usedLeft[leftIndex]=False
                usedRight[rightIndex]=False
                usedCol[col]=False

        backtrack(curRes,0)
        return res
# @lc code=end

