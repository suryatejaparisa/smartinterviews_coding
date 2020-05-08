"""https://www.hackerrank.com/contests/smart-interviews/challenges/si-diagonal-traversal-of-matrix/problem"""
for i in range(int(input())):
    n = int(input())
    mat = [[int(j) for j in input().split()]for k in range(n)]
    for i in range(n):
        sum, p, q = 0, 0 ,n-1-i
        while q<= n-1:
            sum  += mat[p][q]
            p += 1
            q += 1
        print(sum,end=" ")
    for j in range(n-1):
        sum, p, q = 0, 0 , j+1
        while q<= n-1:
            sum  += mat[q][p]
            p += 1
            q += 1
        print(sum,end=' ')
    print()                