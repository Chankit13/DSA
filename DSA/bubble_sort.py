# Here is the implementation of bubble sort

nums = [1,4,2,7,3,8,5,9,6]

# bubble sort works on adjacent swaps  

def bubble_sort(nums):
    n = len(nums)
    for i in range(n-2,-1,-1):
        for j in range(0,i+1):
            if nums[j]> nums[j+1]:
                nums[j], nums[j+1]= nums[j+1], nums[j]


bubble_sort(nums)
print(nums)

# time complexity = 0(N(N+1)/2)= O(N^2)
# for average and worst case 

# now add changes for best case


nums = [1,2,3,4,5,6,7,8,9] 
def bubble_sort(nums):
    n = len(nums)
    for i in range(n-2,-1,-1):
        is_swap = False # this is used is array is already sorted
        for j in range(0,i+1):
            if nums[j]> nums[j+1]:
                nums[j], nums[j+1]= nums[j+1], nums[j]
                is_swap = True
        if is_swap ==False:
            return

bubble_sort(nums)
print(nums)
