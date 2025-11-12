# print number from 1 to N using tail recursion


def func(i,N):
    if N<i:
        return
    func(i,N-1)
    print(N)

func(1,5)