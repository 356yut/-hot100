#
# @lc app=leetcode.cn id=131 lang=python3
#
# [131] 分割回文串
# 先动态处理一下哪些是回文
# 注意动态规划要倒着来，然后i从n到0
# 回溯记得是每次更新start

# @lc code=start
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n=len(s)
        dp = [[False] * n for _ in range(n)]
        for i in range(n-1,-1,-1):
            for j in range(i,n):
                dp[i][j]= s[i]==s[j] and (j-i<=1 or dp[i+1][j-1])
        res=[]
        def dfs(start,curS):
            if start==n:
                res.append(curS)
                return
            for end in range(start,n):
                if dp[start][end]:
                    dfs(end+1,curS+[s[start:end+1]])
        dfs(0,[])
        return res
                
# @lc code=end

