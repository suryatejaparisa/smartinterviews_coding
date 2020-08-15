def permuteRec(idx, cur):
    if idx == n: 
        return
    if len(cur) > 0: 
        print(cur) 
    for i in range(idx + 1, n):
        cur += s[i]
        permuteRec(i, cur)
        cur = cur[:len(cur) - 1]
        
s = sorted("cba")
n = len("cba")
permuteRec(-1, "") 
