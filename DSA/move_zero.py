'''
problem statement is to move zeroes to the end of array
'''


arr = [1,2,0,3,0,4,0,5]

def move_zero(arr):
    n= len(arr)
    i=0
    while i<len(arr):
        if arr[i]==0:
            break
        i+=1
    if i==len(arr):
        return arr
    j= i+1
    while j<len(arr):
        if arr[j]!=0:
            arr[i],arr[j]=arr[j],arr[i]
            i+=1
        j+=1
    return arr
print(move_zero(arr))

