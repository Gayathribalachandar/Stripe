def brace_expansion(s):
    l=s.index('{')
    r=s.index('}')
    p=s[:l]
    su=s[r+1:]
    t=s[l+1:r].split(',')
    return [p+i+su for i in t]

def follow_up(s):
    if '{' not in s and '}' not in s:
        return [s]
    l=s.index('{')
    r=s.index('}')
    if l>r:
        return [s]
    t=s[l+1:r].split(',')
    if len(t)<2:
        return [s]
    p=s[:l]
    su=s[r+1:]
    return [p+i+su for i in t]
