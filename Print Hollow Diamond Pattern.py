"""https://www.hackerrank.com/contests/smart-interviews/challenges/si-print-hollow-diamond-pattern/problem
"""
size = int(input())
c = 0
for i in range(size):
    n = int(input())
    c += 1
    print("Case #{0}:".format(c))
    pat = []
    for j in range(int(n/2)-1):
        pat += [("*"+" "*((2*j)+1)+"*").center(n)]
    print("*".center(n))
    print("\n".join(pat+["*"+" "*(n-2)+"*"]+pat[::-1]))
    print("*".center(n))