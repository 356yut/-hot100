#
# @lc app=leetcode.cn id=394 lang=python3
#
# [394] 字符串解码
# 

# @lc code=start
class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        res=""
        multi=0
        for ch in s:
            if ch=='[':
                stack.append([multi,res])
                multi,res=0,""
            elif ch==']':
                cur_multi,cur_res=stack.pop()
                res=cur_res+cur_multi*res
            elif '0'<=ch<='9':
                multi=multi*10+int(ch)
            else:
                res+=ch
        return res
                
                
        
# @lc code=end

