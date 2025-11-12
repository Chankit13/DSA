# program to count number of digits
n = 12345 

def count_num(n):
    num = n
    count = 0
    while num>0:
        count +=1 
        num = num//10
    return count
n = 12345 
print("total digit count is :" ,count_num(n))

# Time complexity = O(logN) and base of lof is the number which devided the iteraiton
# in this example that number is 10

# alternative of this code using another approach which is easy
from math import *

def count_digit(n):
    if n==0:
        return 1
    return int((log10(abs(n))+1))
n= int(input("enter the number"))
print("digit count: ", count_digit(n))




    