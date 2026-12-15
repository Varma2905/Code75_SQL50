class Solution(object):
    def minReorder(self, n, connections):
        """
        :type n: int
        :type connections: List[List[int]]
        :rtype: int
        """
        graph=[[] for _ in range(n)]

        for a, b in connections:
            graph[a].append((b,1))
            graph[b].append((a,0))

        visited=[False] * n
        def dfs (city):
            visited[city]=True

            count=0

            for neg, cost in graph[city]:
                if not visited[neg]:
                    count+=cost
                    count+=dfs(neg)

            return count

        return dfs(0)        