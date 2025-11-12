# check whether number is palindrome or not

n = 1234
num = n
result = 0

while num>0:
    last_d = num%10
    result = (result*10)+last_d
    num = num//10
if n==result:
    print("palindrome")
else:
    print("not palindrome")