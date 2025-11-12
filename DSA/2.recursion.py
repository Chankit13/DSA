# factorial of a number using recursion


def fact(n):
    if n==1 or n==0:
        return 1 
    return n*fact(n-1)
    

n = int(input("enter a number to find factorial"))
print(fact(n))