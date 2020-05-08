"""
https://www.hackerrank.com/contests/smart-interviews/challenges/si-product-of-2-matrices/problem
"""
for _ in range(int(input())):
    n1, m1 = map(int,input().split())
    mat1 = [[int(i) for i in input().split()]for j in range(n1)]
    n2, m2 = map(int,input().split())
    mat2 = [[int(i) for i in input().split()]for j in range(n2)]
    mat = [[0]*m2 for i in range(n1)]
    for i in range(n1):
        for j in range(m2):
            mat[i][j] = 0
    for i in range(n1):
        for j in range(m2):
            for k in range(m1):
                mat[i][j] += mat1[i][k] * mat2[k][j]  
    
    for i in range(n1):
        for j in range(m2):
            print(mat[i][j],end=" ")
        print() 
            