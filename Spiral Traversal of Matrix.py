"""
https://www.hackerrank.com/contests/smart-interviews/challenges/si-spiral-traversal-of-matrix/problem
"""
for i in range(int(input())):
    n  = int(input())
    mat = [[int(j) for j in input().split()]for k in range(n)]
    pr, pc, qr, qc = 0, 0 , n-1, n-1
    while(pr<qr and pc<qc):
        for _ in range(pc,qc+1):
            print(mat[pr][_],end=" ")
        pr += 1
        for _ in range(pr,qr):
            print(mat[_][qc],end=" ")
        qc -= 1
        for _ in range(qc+1,pc-1,-1):
            print(mat[qr][_],end=" ")
        qr -= 1
        for _ in range(qr,pr-1,-1):
            print(mat[_][pc],end=" ")
        pc += 1
    if n%2 ==1:
        print(mat[int(n/2)][int(n/2)],end=" ")
    print()