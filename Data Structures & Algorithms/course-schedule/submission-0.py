class Solution:
    def canFinish(self, numCourses: int, preqs: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for i in range(numCourses)]
        for src, dst in preqs:
            indegree[dst] += 1
            adj[src].append(dst)

        q = deque()
        for n in range(numCourses):
            if indegree[n] == 0:
                q.append(n)
            
        finish = 0
        while q:
            node = q.popleft()
            finish += 1
            for dep in adj[node]:
                indegree[dep] -= 1
                if indegree[dep] == 0:
                    q.append(dep)
        
        return finish == numCourses