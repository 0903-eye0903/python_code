#!/usr/bin/python
#coding=utf-8

#1+2+3+4+5

num = int(input("enter your number: "))

sum = 0
i=1
while(i<=num):
    print(f"The number is:{i}")
    sum = sum + i # sum += i
    i=i+1 #i += 1
print(f"the total is:{sum}")
