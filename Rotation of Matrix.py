"""https://www.hackerrank.com/contests/smart-interviews/challenges/si-rotation-of-matrix/problem
"""
c = 0
for i in range(int(input())):
    n = int(input())
    c += 1
    mat = [[int(j) for j in input().split()]for k in range(n)]
    print("Test Case #{0}:".format(c))
    for p in range(n):
        for q in range(n):
            print(mat[n-q-1][p],end=" ")
        print()