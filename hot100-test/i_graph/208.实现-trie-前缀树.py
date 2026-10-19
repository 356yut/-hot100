#
# @lc app=leetcode.cn id=208 lang=python3
#
# [208] 实现 Trie (前缀树)
#
from typing import List
# @lc code=start
class TrieNode:
    def __init__(self):
        self.children=[None]*26
        self.isEnd=False
class Trie:
    def __init__(self):
        self.root=TrieNode()

    def insert(self, word: str) -> None:
        current=self.root
        for char in word:
            if not current.children[ord(char)-97]:
                current.children[ord(char)-97]=TrieNode()
            current=current.children[ord(char)-97]
        current.isEnd=True

    def search(self, word: str) -> bool:
        current=self.root
        for char in word:
            if not current.children[ord(char)-97]:
                return False
            current=current.children[ord(char)-97]
        if not current.isEnd:
            return False
        return True

    def startsWith(self, prefix: str) -> bool:
        current=self.root
        for char in prefix:
            if not current.children[ord(char)-97]:
                return False
            current=current.children[ord(char)-97]
        return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
# @lc code=end

