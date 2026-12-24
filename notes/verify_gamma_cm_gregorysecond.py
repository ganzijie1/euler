from flint import fmpq,fmpq_series,ctx
from sympy import primerange
from math import factorial
ctx.cap=250
B=fmpq_series([fmpq(1,j+1) for j in range(ctx.cap)]).inv()
count=0
for a in (2,3,8,71,193):
    Q=B*((1-fmpq_series([0,1]))**(a-1)-a)
    sums=[0]
    for i in range(1,ctx.cap): sums.append(sums[-1]+Q[i]/i)
    for p in primerange(5,121):
        def mod(x): return int(x.numerator)*pow(int(x.denominator),-1,p)%p
        q=mod(fmpq(a-a**p,factorial(p)))
        coeff=[0,0]+[(-1)**r*(a**r-a)*pow(r*(r-1),-1,p)%p for r in range(2,p)]

        E=[1]
        c=1
        for R in range(1,p-1):
            if R>1:
                E.append(0)
                for i in range(len(E)-1,0,-1): E[i]=(E[i]+E[i-1]*pow(R-1,-1,p))%p
                c+=mod(B[R])
            y=q+(1-a)*c-sum(coeff[i+1]*E[i] for i in range(1,len(E)))
            assert (mod(p*sums[p-1+R])-y)%p==0,(p,a,R)
            count+=1
print(count)
