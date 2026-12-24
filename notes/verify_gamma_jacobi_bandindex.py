"""Exact realization of the two output axes on a short support."""
from math import comb,lcm,prod
from fractions import Fraction as Q
from sympy import factorint


def check(h):
    a=m=2*h
    k=a.bit_length()-1
    if 2**k<a:
        k+=1
    T=2**k
    n=12*h
    H=[Q(0)]
    for j in range(1,n+1):
        H.append(H[-1]+Q(1,j))
    A=[Q(0)]*(n+1)
    B=[Q(0)]*(n+1)
    A[T-1]=1
    for j in range(m+2):
        t=a+j
        F=comb(2*t+m-1,m)
        beta=(-1)**j*comb(m+1,j)*F
        B[2*t-1]+=beta
        B[t-1]-=beta
        if j>m:
            continue
        U=Q((-1)**(m-j)*comb(m,j)*F,2**m)
        r=[Q(0)]*m
        for i in reversed(range(h)):
            lag=(-1)**j*comb(a+i+j-1,j)*comb(a+i+m,m-j)
            residue=Q(F*lag*(m-2*i)*comb(m,2*i),2)
            r[i]=r[2*i]/2-residue if i else -2*residue
        c=-k*U-sum(r[i]/(T+i) for i in range(h))
        A[2*t-1]+=c
        A[t-1]-=c
    Y=sum(x*y for x,y in zip(A,H))
    beta_den=(m+2)*comb(2*a+2*m+1,m+2)
    assert sum(x*y for x,y in zip(B,H))==Q(1,beta_den)
    D1=lcm(Y.denominator,*(x.denominator for x in A))
    assert D1<=2**(m+h+2)*lcm(*range(1,8*h+3))**2
    D=lcm(*(comb(n,i) for i in range(8*h+2)))
    for idx,vec in enumerate(([x-Y*beta_den*y for x,y in zip(A,B)],
                              [beta_den*y for y in B])):
        c=[D1*D*x for x in vec]
        assert sum(c)==(1-idx)*D1*D
        assert sum(x*y for x,y in zip(c,H))==idx*D1*D
        assert all(x%comb(n,j)==0 for j,x in enumerate(c))
        assert all(sum(x/(j+1+i) for j,x in enumerate(c))==0 for i in range(h))
        logs={}
        for j,x in enumerate(c):
            for p,e in factorint(j+1).items():
                logs[p]=logs.get(p,0)+x*e
        assert not any(logs.values())
        r=[sum(c[i]*comb(j,i)/comb(n,i) for i in range(j+1)) for j in range(n+1)]
        for j in list(range(h))+list(range(n-h+1,n+1)):
            assert sum(r[i]*comb(n-i,j) for i in range(n-j+1))==0


if __name__=="__main__":
    for h in range(1,14):
        check(h)
    print("verified 26 integral axis vectors")
