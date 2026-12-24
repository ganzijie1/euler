from flint import fmpq_series,ctx,fmpq
from math import comb,factorial
from sympy import primerange
ctx.cap=400
B=fmpq_series([fmpq(1,i+1) for i in range(ctx.cap)]).inv()
count=0
for k in range(1,11):
    for a in (1,9,91):
        C=fmpq_series([0]*(k+1)+[(-1)**i*comb(a-1,i) for i in range(a)])
        Q=C*B
        D=C*B**(k+1)
        sums=[0]
        for i in range(1,ctx.cap): sums.append(sums[-1]+Q[i]/i)
        for p in primerange(k+2,min(99,399//k+1)):
            h=sum((-1)**i*comb(k+1,i)*(a+i)**(k*p) for i in range(k+2))
            y=fmpq((-1)**(k*p)*p**(k-1)*h,k*factorial(k*p))
            for r in range(min(p-1,ctx.cap-k*(p-1))):
                if r!=k: y+=(-1)**k*D[r]/(r-k)
                if r>=k:
                    z=p**k*sums[k*(p-1)+r]-y
                    assert int(z.numerator)%p==0 and int(z.denominator)%p,(k,a,p,r)
                    count+=1
print(count)
