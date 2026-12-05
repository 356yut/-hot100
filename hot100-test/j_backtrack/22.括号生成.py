#
# @lc app=leetcode.cn id=22 lang=python3
#
# [22] 括号生成
#

# @lc code=start
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        if n==0:
            return []
        res=[]
        self.backtarck(n-1,n,res,'(')
        return res
    
    def backtarck(self,left: int,right: int,res: list[str],curRes: str):
        if right==0:
            res.append(curRes)
            return
        if left>0:
            self.backtarck(left-1,right,res,curRes+'(')
        if right>0 and left<right:
            self.backtarck(left,right-1,res,curRes+')')
# @lc code=end()

