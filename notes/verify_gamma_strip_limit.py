"""Check the explicit dyadic discrepancy fractions with rational arithmetic."""
from flint import fmpq as Q
from math import comb
import mpmath as mp
def vp(x,p):
    count=0
    while x and x%p==0:
        count+=1
        x//=p
    return count
def check(m,N):
    B=2**m
    C=[Q(0)]
    ans=sum(Q(1,i) for i in range(1,B))
    primes=[p for p in range(B+1,2*B) if all(p%i for i in range(2,p))]
    counts=[0]*len(primes)
    records=[0]*len(primes)
    for d in range(1,N+1):
        j=d-1
        if j:
            # D(f)-D((f(x/2)+f((x+1)/2))/2)=f(0)-integral(f).
            C.append((sum(comb(j,i)*C[i] for i in range(j))-Q(2**(j+1),j+1))/(2**(j+1)-2))
        ans+=(-1)**j*(C[j]-Q(m,d))*sum(Q(1,s**d) for s in range(B,2*B))
        num,den=int(ans.numerator),int(ans.denominator)
        if d&(d-1)==0 and vp(d,2)>vp(m,2):
            assert vp(den,2)==m*d+vp(d,2)-vp(m,2)
        for idx,p in enumerate(primes):
            w=vp(2**(p-1)-1,p)
            a=0
            while p**(a+1)<=d: a+=1
            if d>(p-1)*p**a and d+vp(d,p)>records[idx]:
                assert vp(den,p)==d+vp(d,p)+w+1+a
                counts[idx]+=1
            records[idx]=max(records[idx],d+vp(d,p))
        err=mp.euler-mp.mpf(num)/den
        assert (-1)**(d+1)*err>0
    print(B,N,counts,den.bit_length(),mp.nstr(err,8),flush=True)
mp.mp.prec=1600
for m in [1,2,3,4]:
    check(m,240)

