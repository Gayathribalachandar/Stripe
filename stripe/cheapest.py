def findCheapestPrice(n, flights, src, dst, k):
    INF=float('inf')
    cost=[INF]*n
    cost[src]=0
    for _ in range(k+1):
        temp=cost[:]
        for u,v,w in flights:
            if cost[u]!=INF and cost[u]+w<temp[v]:
                temp[v]=cost[u]+w
        cost=temp
    return -1 if cost[dst]==INF else cost[dst]
