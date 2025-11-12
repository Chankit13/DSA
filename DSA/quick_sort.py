# it uses Pivot 
'''
step 1 : pick a pivot
        - it can be first element
        - it can be last element 
        - it can be middle element
        - it can be any random element
step 2 : put pivot at its correct poistion/index

'''
# in this code , we are going to pick first element
arr = [1,4,2,7,3,8,5,9,6]
def partiton(arr,low,high):
        pivot = arr[low]
        i=low
        j=high
        while i<j:
                while pivot>=arr[i] and i<=high-1:
                        i+=1
                while pivot<arr[j] and j>=low+1:
                        j-=1
                if i<j:
                        arr[i], arr[j]= arr[j], arr[i]
        arr[low], arr[j]= arr[j],arr[low]
        return j
   
                





         



    

