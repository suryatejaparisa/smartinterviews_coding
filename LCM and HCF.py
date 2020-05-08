"""
https://www.hackerrank.com/contests/smart-interviews/challenges/si-lcm-and-hcf/problem
"""
import sys
for _ in range(int(input())):
    m, n = map(int,input().split())
    big, small = 0, 0
    if m > n:
        big = m
        small = n
    else:
        big = n
        small = m
    if (big-small)> small :
            while(not(m % small == 0 and n % small == 0)):
                small -= 1
            print(m*n//small,end=" ")
            print(small)
    else:
            while(not(big % m == 0 and big % n == 0)):
                big += 1
            print(big,end=" ")
            print((m*n)//big)
            
            
for _ in range(int(input())):
    m, n = map(int,input().split())
    temp1,temp2 = m, n
    while temp2 != 0:
        t = temp2;
        temp2 = temp1%temp2;
        temp1 = t;
    print((m*n)//temp1,end=" ")
    print(temp1)
        
    
    
    
    
    
        
    
    
    
    
        
    
    
    
    
    
    