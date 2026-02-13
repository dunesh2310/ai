from collections import deque 
def bfs(graph,start,des):
    queue=deque([[start]])
    vis=[[start]]
    while queue:
        path=queue.popleft()
        node=path[-1]
        if node==des:
            return path
        for nei in graph[node]:
            if nei not in vis:
                vis.append(nei)
                newpath=list(path)
                newpath.append(nei)
                queue.append(newpath)
    return None 
graph={
    'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':['F'],'F':[]}
pat=bfs(graph,'A','F')
print(pat)    