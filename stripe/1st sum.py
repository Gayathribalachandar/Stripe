def compute_penalty(log,closing_time):
    p=0
    n=len(log)
    for i in range(n):
        if i<closing_time:          
            if log[i]=='N':
                p+=1
        else:                          
            if log[i]=='Y':
                p+=1
    return p



def fun(log):
    m= float('inf')
    b= 0
    for c in range(len(log) + 1):
        p= compute_penalty(log, c)
        if p<m:
            m=p
            b=c
    return b   


def function(s):
    st=[]
    c=0
    l=[]
    for i in s:
        if i=="END":
            temp=[]
            while st and st[-1]!="B":
                temp.append(st.pop())
            st.pop()
            l.append(calculateclosing(temp))
        elif i=="BEGIN":
            st.append("B")
        else:
            st.append(s[i])
    return(l)
