#
# @lc app=leetcode.cn id=17 lang=python3
#
# [17] 电话号码的字母组合
# 注意是curRes+c，不是join

# @lc code=start
class Solution:
    def __init__(self):
        self.res=[]
        self.charsList=['','','abc','def','ghi','jkl','mno','pqrs','tuv','wxyz']
    def letterCombinations(self, digits: str) -> list[str]:
        self.backtarck(digits,0,'')
        return self.res
    def backtarck(self, digits:str, i: int, curRes: str):
        if i==len(digits):
            self.res.append(curRes)
            return
        for c in self.charsList[int(digits[i])]:
            self.backtarck(digits,i+1,curRes+c)
            
# @lc code=end

