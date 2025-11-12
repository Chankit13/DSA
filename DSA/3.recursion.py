# reverse an array 
'''
array can be reversed in three ways :
1. using reverse function
2. using string slicing
3. using recursion
'''

# using recursion

num= [ 1,2,3,4,5,6,7,8,9,10]
left = 0
right = len(num)-1

def arr_rev(left , right, num):
    if left>=right:
        return num
    num[left], num[right]= num[right],num[left]
    arr_rev(left+1, right-1,num)


arr_rev(left, right ,num)
print(num)

# using while loop

num= [ 1,2,3,4,5,6,7,8,9,10]
left = 0
right = len(num)-1
while left<=right:
    num[left], num[right]= num[right],num[left]
    left +=1
    right-=1
print(num)
