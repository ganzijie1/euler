from math import factorial
from flint import arb, ctx, fmpq


def check(N=1024, order=9):
    ctx.prec = 320
    gamma = arb.const_euler()
    e = arb(1).exp()
    p,q = [fmpq(0),fmpq(1)],[1,2]
    for j in range(1,N):
        p.append(2*(j+1)*p[-1]-j*j*p[-2]-1+fmpq(2,j+1))
        q.append(2*(j+1)*q[-1]-j*j*q[-2])
    row = [(arb(x)-gamma*y)/factorial(i) for i,(x,y) in enumerate(zip(p,q))]
    D = 1
    for k in range(order+1):
        if k:
            D = k*D+(-1)**k
        B = 2*D*factorial(k)-e*D**2
        loss = B-sum(row)
        assert loss>0
        print(k,D,loss.str(5))
        row = [i*row[i] for i in range(1,len(row))]


if __name__ == "__main__":
    check()
