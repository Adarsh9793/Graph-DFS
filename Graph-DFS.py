# DFS Implementation using Adjacency Matrix in Python

adjMatrix = [[0,1,1] , [1,0,1] , [1,1,0]]

def dfs(adjmatrix , src):
    vis = dict()
    vis[src] = 1
    nodes = []
    nodes.append(src)

    while len(nodes) != 0:
        currNode = nodes.pop()
        print(currNode , end = " ")

        for i in range(len(adjmatrix)):
            if adjmatrix[currNode-1][i] == 1 and vis.get(i+1) != 1:
                vis[i+1] = 1
                nodes.append(i+1)

dfs(adjMatrix , 2)