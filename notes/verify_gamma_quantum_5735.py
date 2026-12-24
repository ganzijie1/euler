from fractions import Fraction as Q
from math import factorial


def val(x,p):
    if not x:
        return float("inf")
    if isinstance(x,Q):
        return val(x.numerator,p)-val(x.denominator,p)
    v=0
    while x%p == 0:
        v+=1
        x//=p
    return v


def compute(N):
    facts=[factorial(i) for i in range(N+1)]
    H=[Q(0)]
    for i in range(1,N+1):
        H.append(H[-1]+Q(1,i))
    c=Q(14,5)
    A=[35*h for h in H]
    B=[Q(1)]*(N+1)
    for m,scale,coeff in [(5,c,-7),(7,1/c,-5),(35,c*c,1)]:
        for n in range(N,m-1,-1):
            for j in range(1,n//m+1):
                k=n-m*j
                w=(scale**j*(facts[n]//(facts[k]*facts[j])))**2
                A[n]+=w*(A[k]+coeff*H[j]*B[k])
                B[n]+=w*B[k]
    return A,B


if __name__=="__main__":
    N=343
    A,B=compute(N)
    for p in (5,7):
        for a,b in zip(A,B):
            assert val(a,p)>=1 and val(b,p)>=0
        last=None
        for h in range(1,4):
            n=p**h
            assert val(B[n]-2,p)>=1
            r=A[n]/(24*B[n])
            print(p,h,val(r,p),val(r-last,p) if last else '-',r.denominator.bit_length())
            last=r
