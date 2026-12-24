from flint import fmpq_series,fmpq,ctx,fmpz_poly
from sympy import primerange
ctx.cap=420
x=fmpz_poly([0,1])
B=fmpq_series([fmpq(1,i+1) for i in range(ctx.cap)]).inv()
count=0
for k in range(2,9):
    weights=[3**k-2**k,1-3**k,2**k-1]
    for p in primerange(k+2, min(72,399//k)):
        for u in (3,p//2,p-k-2):
            n=k*p+u
            if not 0<u<p-k-1 or n>=ctx.cap: continue
            for j in range(1,k+1):
                T=n-j*(p-1)
                for r in [T,T+1,T+p]:
                    if r>n:continue
                    H=x**3*(1-x)**r
                    E=sum(w*H(x**b) for b,w in enumerate(weights,1))
                    Q=B*fmpq_series((E//x)(1-x).coeffs())
                    S=sum(Q[i]/i for i in range(1,n+1))
                    v=p**j*S*n
                    if r==T:v-=(-1)**j*sum(w*pow(b,r,p) for b,w in enumerate(weights,1))
                    assert int(v.numerator)%p==0 and int(v.denominator)%p,(p,k,u,j,r)
                    count+=1
print(count)
