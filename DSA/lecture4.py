# how to find factor of a number 
# approach -  use loop till n/2 - example 36/2 = 18
n = int(input("enter a number to find factor"))
m = int(n/2)
num_list = []
for i in range(1,m+1):
    if n%i == 0:
        num_list.append(i)
num_list.append(n)
print(num_list)


# using optimsl solution
# approach  - use loop till sqrt(n) - example sqrt(36) = 6
# it is more optimal as number of iteration decreased

from math import sqrt

num = int(input("enter a number to find factors"))
result = []
for i in range(1, int(sqrt(num))+1):
    if num%i ==0:
        result.append(i)
        if num//i != i:
            result.append(num//i)
result.sort()          
print(result)


# time complexity = O(sqrt(N) + O(N(logN)))
# psace complexity = 0(k) where n is number of factors of number
