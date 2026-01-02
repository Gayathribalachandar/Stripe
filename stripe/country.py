from collections import defaultdict
def fn(i):
    d=defaultdict(list)
    k=i.split(':')
    for j in k:
        s,t,c,ct=k.split(',')
        d[s].append((t,int(ct)))
    def dfs(s,t,vis):
        if s not in d or t not in d:
            return -1
        if s==t:
            return 0
        vis.add(s)
        for n,val in d[s]:
            if n not in vis:
                r=dfs(n,t,vis)
                if r!=-1:
                    m=min(m,ct+r)
    return -1