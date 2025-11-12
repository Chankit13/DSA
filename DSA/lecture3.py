# check whether number is armstrong or not
''' 
armstdrong number is define as the number r that is equal to the sum of its own digits 
each raised to the power of the total number of digits in the number
for example 153, 1634 '''

# implementation

n = int(input("enter the number you want to check whether it is armstrong or not"))
num= n 
total = 0

nod = len(str(num))
while num>0:
    last_d= num%10
    total = total + (last_d**nod)
    num = num//10
if total==n:
    print(f"{n} is an armstrong number")
else:
    print(f"{n} is not an armstrong number")

# time complexity is O(log 10 (N))
# space complexity is O(1) because of constant space 
