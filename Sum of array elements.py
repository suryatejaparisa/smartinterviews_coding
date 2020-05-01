"""https://www.hackerrank.com/contests/smart-interviews/challenges/si-sum-of-array-elements/problem
"""
for i in range(int(input())):
    n = int(input())
    arr = list(map(int,input().split(" ",n-1)))    
    print(sum(arr))