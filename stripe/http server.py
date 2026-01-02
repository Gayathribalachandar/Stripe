def fn(h,a):
    d=h.split(',')
    m=[]
    for i in h:
        k=i.strip()
        if k in a:
            m.append(k)
    return m