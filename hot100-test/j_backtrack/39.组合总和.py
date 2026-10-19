#
# @lc app=leetcode.cn id=39 lang=python3
#
# [39] 组合总和
#

# @lc code=start
class Solution:
    def __init__(self):
        self.res=[]
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res=[]
        def backtarck(i: int,path: list[int],remain: int):
            if remain==0:
                res.append(path.copy())
                return 
            if remain<0:
                return
            for j in range(i,len(candidates)):
                path.append(candidates[j])
                backtarck(j,path,remain-candidates[j])
                path.pop()
        backtarck(0,[],target)
        return res
# @lc code=end

class Solution:
    def __init__(self):
        self.res=[]
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        self.backtrack(candidates,target,0,[])
        return self.res
    def backtrack(self, candidates: list[int], remain: int, i: int,curRes: list[int]):
        if i==len(candidates):
            if remain==0:
                self.res.append(curRes.copy())
            return
        num=candidates[i]
        for j in range(remain//num+1):
            for _ in range(j):
                curRes.append(num)
            self.backtrack(candidates,remain-num*j,i+1,curRes)
            for _ in range(j):
                curRes.pop()