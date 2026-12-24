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
    return out

for a in range(3,9):
    prev=block(a,0)
    for n in range(1,11):
        rows=block(a,n)
        for j in range(a-1):
            rows.append([sum(comb(j,i)*comb(a-1,k)*(-1)**k*n**(a-1-k)*rows[i+k][l]
                        for i in range(j+1) for k in range(a)) for l in range(a-1)])
        for h in range(a):
            for l in range(a-1):
                assert prev[h][l]==sum(comb(a-1,j)*Q(-1,n)**j*rows[h+j][l] for j in range(a))/n
        prev=rows[:a]
    print(a,"OK")
