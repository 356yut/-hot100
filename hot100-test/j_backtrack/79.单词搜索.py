#
# @lc app=leetcode.cn id=79 lang=python3
#
# [79] 单词搜索
# 注意函数写在大程序里面，然后注意提前计算字符数量。每个字母有多少个，就是使用counter函数计算

# @lc code=start
from collections import Counter
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        cnt_board = Counter(c for row in board for c in row)
        cnt_word = Counter(word)
        for c, v in cnt_word.items():
            if cnt_board[c] < v:
                return False
        def dfs(index,i,j):
            if index==len(word):
                return True
            if 0<=i<m and 0<=j<n and board[i][j]==word[index]:
                temp=board[i][j]
                board[i][j]='0'
                for di,dj in ((0,1),(0,-1),(1,0),(-1,0)):
                    if dfs(index+1,i+di,j+dj):
                        return True
                board[i][j]=temp
            return False
        for i in range(m):
            for j in range(n):
                if dfs(0,i,j):
                    return True
        return False
        
    
# @lc code=end

