class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        remc = numCourses
        q = deque()
        graph = defaultdict(list)
        indegree = [0] * numCourses

        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1
        
        for c in range(numCourses):
            if not indegree[c]:
               q.append(c)

        def bfs(q):
            taken = 0
            while q:
                course = q.popleft()
                taken += 1
                for nxt in graph[course]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        q.append(nxt)
            return taken
        if not q:
            return False
        taken = bfs(q)
        return taken == numCourses