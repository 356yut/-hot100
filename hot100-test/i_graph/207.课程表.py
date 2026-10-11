#
# @lc app=leetcode.cn id=207 lang=python3
#
# [207] 课程表
#

# @lc code=start
import collections
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        edges = collections.defaultdict(list)
        indeg = [0] * numCourses

        for info in prerequisites:
            edges[info[1]].append(info[0])
            indeg[info[0]] += 1
        
        q = collections.deque([u for u in range(numCourses) if indeg[u] == 0])
        visited = 0

        while q:
            visited += 1
            u = q.popleft()
            for v in edges[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)

        return visited == numCourses
                
# @lc code=end
class Solution2:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        preDict={}
        for list in prerequisites:
            new=preDict.get(list[0],[])
            new.append(list[1])
            preDict[list[0]]=new
        
        while(True):
            fresh=[]
            for key,value in preDict.items():
                flag=True
                for i in value:
                    if i in preDict:
                        flag=False
                        break
                if flag: fresh.append(key)
            for key in fresh:
                del preDict[key]
            if not fresh:
                break
        if len(preDict):
            return False
        return True
