# implementation of linear search 
# return the index of first occurence of searched elemnt

nums = [1,2,3,4,5,6]
a= int(input("enter the element to search"))
def linear_search(nums,a):
    n = len(nums)
    for i in range(0,n):
        if nums[i]==a:
            return i
    return None
print(linear_search(nums,a))