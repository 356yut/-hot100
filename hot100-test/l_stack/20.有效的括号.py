#
# @lc app=leetcode.cn id=20 lang=python3
#
# [20] 有效的括号
#

# @lc code=start
class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for char in s:
            if len(stack)==0 or char=='(' or char=='{' or char=='[':
                stack.append(char)
            else:
                pre=stack.pop()
                if (char==')' and pre=='(') or (char=='}' and pre=='{') or (char==']' and pre=='['):
                    continue
                else:
                    return False
        if len(stack)==0:
            return True
        else:
            return False
                
                
# @lc code=end

