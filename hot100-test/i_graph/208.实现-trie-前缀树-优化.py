#
# @lc app=leetcode.cn id=208 lang=python3
#
# [208] 实现 Trie（前缀树）- 优化版
#

from typing import List, Optional


# @lc code=start
class TrieNode:
    """Trie 节点：固定数组适合题目限定的小写英文字母。"""

    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: List[Optional["TrieNode"]] = [None] * 26
        self.is_end = False


class Trie:
    _A_ORD = ord("a")

    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            index = ord(char) - self._A_ORD
            child = node.children[index]
            if child is None:
                child = TrieNode()
                node.children[index] = child
            node = child
        node.is_end = True

    def _find(self, text: str) -> Optional[TrieNode]:
        """返回 text 对应的节点；路径不存在时返回 None。"""
        node = self.root
        for char in text:
            node = node.children[ord(char) - self._A_ORD]
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._find(prefix) is not None


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
# @lc code=end
