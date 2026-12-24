"""Check integer moments, local poles, and the main projection by exact arithmetic."""
from fractions import Fraction as Q
from math import comb
from sympy import primerange
from flint import fmpz_mat

def verify(N,J,Y,k):
    primes=list(map(int,primerange(2,N+J+1)))
    H=[Q(0)]
    for i in range(1,N+J+1):
        H.append(H[-1]+Q(1,i))
    D=1
    for p in primes:
        if p<=2*J:
            q=p
            while q*p<=N+J:
                q*=p
            D*=q
    smooth=[True]*(N+J+1)
    for p in primes:
        if p>Y:
            for j in range(p,len(smooth),p):
                smooth[j]=False
    def vector(a,p=0):
        nodes=[s for s in range(a,a+J+1) if smooth[s]]
        assert len(nodes)>k
        M=fmpz_mat([[comb(s-a,i) for i in range(k)] for s in nodes])
        B,U=M.hnf(transform=True)
        basis=fmpz_mat(U.tolist()[k:]).lll().tolist()
        assert not any((fmpz_mat(basis)*M).entries())
        if p:
            z=next(row for row in basis if row[0]%p)
            h=a+k-1-nodes[0]
            assert 0<h<k
        else:
            z=basis[0]
            h=next(i for i in range(k,J+1) if sum(w*comb(s-a,i) for s,w in zip(nodes,z)))
        c=[D*int(w)*comb(s+h-1,h) for s,w in zip(nodes,z)]
        S=sum(c)
        A=sum(w*H[s-1] for s,w in zip(nodes,c))
        assert S==D*sum(int(w)*comb(s-a,h) for s,w in zip(nodes,z))
        if not p:
            assert S
            return S,A
        assert not S
        t=a+k-1
        l,r=t-a-h,a+J-t
        A*=comb(t-1,l)*comb(t+r,r)
        assert A.denominator==p
        return h,A
    S,A=vector(N//4)
    orders=[]
    for p in primes:
        if 2*J<p<=N:
            h,B=vector(N//p*p-k+1,p)
            orders.append(h)
            ap=A*p
            A+=B*((-ap.numerator*pow(ap.denominator*B.numerator,-1,p))%p)
    assert A.denominator==1
    print(N,J,Y,k,len(orders),min(orders),max(orders),abs(S).bit_length(),flush=True)

if __name__=="__main__":
    verify(256,44,43,23)
    verify(512,68,67,35)
    verify(1024,104,103,53)

