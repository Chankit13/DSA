# check wheather a strign is plaindrome or not


# using while loop 

a = (input("enter a string"))
left = 0
right= len(a)-1

def is_palindrom(a, left, right):
    while left<right:
        if a[left] != a[right]:
            return False
        left+=1
        right-=1
    return True 

if is_palindrom(a,left,right):
    print("palindrom")
else:
    print("not palindrome")

# using recursion

a = (input("enter a string"))
left = 0
right= len(a)-1

def is_palindrom(a,left,right):
    if left>=right:
        return True
    if a[left]!=a[right]:
        return False
    return is_palindrom(a,left+1,right-1)

if is_palindrom(a,left,right):
    print("yes palindrome")
else:
    print("not palindrome")



