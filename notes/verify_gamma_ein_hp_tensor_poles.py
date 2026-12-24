"""Exact checks of the truncated columns and harmonic factors."""
from fractions import Fraction as Q
from math import comb,factorial as fac
from verify_gamma_ein_hp_tensor import cols
def mul(A,B):
    return [sum(A[i]*B[j-i] for i in range(j+1)) for j in range(len(A))]
def power(t,m,d):
    return [comb(m,j)*t**j if m>=0 else comb(-m+j-1,j)*(-t)**j for j in range(d)]
def block(a,n):
    d=a-1
    one=[Q(1)]+[Q(0)]*(d-1)
    A=[one]
    B=[one]
    for i in range(1,n+1):
        A.append(mul(A[-1],power(Q(1,i),-a,d)))
        B.append(mul(B[-1],power(Q(-1,i),1-a,d)))
    out=[[Q(0)]*d for _ in range(a)]
    J=[[Q(0)]*d for _ in range(a)]
    for j in range(n+1):
        l=n-j
        V=mul(A[l],B[j])
        V=[q*comb(n,j)**a*fac(j) for q in V]
        W=B[j]
        for u in range(l+1,n+1):
            W=mul(W,[(comb(a,k)*u**(a-k)) for k in range(d)])
        W=[q/fac(j)**(a-1) for q in W]
        for h in range(a):
            for k in range(d):
                out[h][k]+=V[k]
                J[h][k]+=W[k]
            V=mul(V,[l,1]+[0]*(d-2))
            W=mul(W,[l,1]+[0]*(d-2))
    assert all(mul(A[n],J[h])==out[h] for h in range(a))
    if a in (3,4):
        X,Y=cols(n,a)
        assert [z[0] for z in J]==X
        assert [z[1] for z in J]==Y
    return J


def mod(q,p):
    return q.numerator*pow(q.denominator,-1,p*p)%(p*p)
count=0
for p in (3,5,7,11):
    for a in range(3,8):
        for N in range(1,min(4,p)):
            n=p*N
            d=a-1
            J=block(a,n)
            for h in range(d):
                expected=mul(power(Q(-1),h-a+1,d),[comb(a,i)*N**(a-i) for i in range(d)])
                for i in range(d):
                    val=sum(comb(h,l)*(-n)**(h-l)*J[l][i] for l in range(h+1))*Q(p)**(i-h)
                    assert mod(val-int(i==h)+p*(-1)**h*expected[i],p)==0
                    count+=1
print(count,"scaled entries OK")

