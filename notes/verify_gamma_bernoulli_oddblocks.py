from flint import fmpq
from math import log


def check(limit):
    H = [fmpq(0)]
    for j in range(1,3*limit+1):
        H.append(H[-1]+fmpq(1,j))
    def f(j):
        return H[j]-fmpq(1,2*j)
    m, Y, S = 0, 1, f(1)
    for X in range(1,limit+1,2):
        if X>Y:
            Y *= 3
            m += 1
        assert S==f(Y)-m*(f(3*X)-f(X))
        if X==Y or X==limit:
            print(X,round(log(int(S.q))/(3*X),7))
        x = 3*(X+1)
        b = fmpq(8*(x**4+2*x*x-9), x*(x*x-1)*(x*x-4)*(x*x-9))
        S += (m+int(X==Y))*b


if __name__=='__main__':
    check(6561)
