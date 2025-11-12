'''
right rotate an array by one
'''

# usign slicing
# it creates new variable
arr = [1,2,3,4,5,6,7,8,9,10]
n= len(arr)
new_arr= [arr[-1]] + arr[:n-1]
print(new_arr)


# without creating new variable 

arr = [1,2,3,4,5,6,7,8,9,10]
n= len(arr)
arr[:]= [arr[-1]] + arr[:n-1]
print(arr)


# time complexity = O(n)

'''
without slicing 
'''

arr = [1,2,3,4,5,6,7,8,9,10]
n=len(arr)
last_element= arr[n-1]
for i in range(n-2,-1,-1):
    arr[i+1]= arr[i]
arr[0]= last_element
print(arr)


