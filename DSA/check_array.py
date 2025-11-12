# problem is to checck array is sorted or not

arr= [-92,14,57,91,67]

def array_sorted(arr):
    n = len(arr)
    for i in range (0,n-1):
        if arr[i]>arr[i+1]:
            return False
    return True
if array_sorted(arr):
    print("array is sorted")
else:
    print("not sorted")

        
# time complexity = O(N)
# space complexity = O(N)