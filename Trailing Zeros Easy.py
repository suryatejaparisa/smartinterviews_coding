"""
https://www.hackerrank.com/contests/smart-interviews/challenges/si-trailing-zeros/problem
"""
for _ in range(int(input())):
    n = int(input())
    c, i = 0, 5
    while(n/i >= 1):
        c += int(n/i)
        i *= 5
    print(c)