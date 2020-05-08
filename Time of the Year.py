"""
https://www.hackerrank.com/contests/smart-interviews/challenges/si-time-of-the-year/problem
"""
from time import strftime,localtime,asctime
for _ in range(int(input())):
    s1 = strftime("%d-%b-%Y %A", localtime(float(input())))
    s2 = s1[:6]
    s3 = s1[6:]
    print(s2.upper()+s3)