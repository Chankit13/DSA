'''
task is to find missing number from array
if lenght in n then from 0 to n , one number is missing

'''

# bu index
num = [1,2,3,4,5,7]
def missing_number(num):
    sum_number = 0
    n = len(num)+1
    a= (n*(n+1)//2)
    for i in range(0,n-1):
        sum_number+=num[i]
    return a-sum_number
print(missing_number(num))

# time complexity = O(N)
# space complexity = O(1)
    
# by number 
num = [1,2,3,4,5,7]
def missing_number(num):
    sum_number = 0
    n = len(num)+1
    a= (n*(n+1)//2)
    for i in num:
        sum_number+=i
    return a-sum_number
print(missing_number(num))