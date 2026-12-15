from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        q = deque()
        graph = defaultdict(list)
        indegree = [0] * numCourses
        order = []

        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1
        
        for c in range(numCourses):
            if not indegree[c]:
               q.append(c)

        if not q:
            return []

        while q:
            course = q.popleft()
            order.append(course)

            if len(order) == numCourses:
                return order
            for nxt in graph[course]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    q.append(nxt)
        return []