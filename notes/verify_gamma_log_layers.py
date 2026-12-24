"""Verify cyclic determinants, denominators and rational ranks in small cases."""
from math import factorial as fac, comb, lcm
from sympy import Matrix, eye, zeros, prod

def check(freq,r):
    M=max(freq)+1
    D=sum(r)
    B=zeros(D)
    v=zeros(D,1)
    E=zeros(len(r),D)
    pos=0
    for a,(i,n) in enumerate(zip(freq,r)):
        E[a,pos]=1
        for j in range(n):
            B[pos+j,pos+j]=i
            if j: B[pos+j-1,pos+j]=1
            v[pos+j]=(i+2)*(j+1)
        pos+=n
    H=eye(D)
    den=lcm(*range(1,M+1))**(max(r)-1)
    C=[]
    leading=1
    for t in range(D):
        assert all(y.is_Integer for y in H*den)
        C.append(H*v)
        leading*=fac(M)**(t//M)*fac(t%M)
        H=H*(B-(t%M)*eye(D))/(1+t%M)
    lhs=abs(Matrix.hstack(*C).det())*leading
    rhs=prod(((i+2)*n)**n for i,n in zip(freq,r))
    rhs*=prod((j-i)**(r[a]*r[b]) for a,i in enumerate(freq) for b,j in enumerate(freq) if a<b)
    assert lhs==rhs
    print("cyclic",freq,r,D)

def rank(m,s,K,d):
    # c^d=2, d=1,2,3. Rows split by the power basis of c.
    rows=[]
    for l,count in enumerate(K):
        for k in range(count):
            for a in range(d):
                row=[]
                for i in range(m+1):
                    for j in range(s+1):
                        row.append(sum(comb(k,t)*i**(k-t+l)*fac(j)//fac(j-t)*2**((j-t)//d)
                            for t in range(min(k,j)+1) if (j-t)%d==a))
                rows.append(row)
    N=(m+1)*(s+1)
    actual=Matrix(rows).rank()
    print("jet",m,s,K,d,actual,N)
    assert actual<=min(N,d*sum(K))
    if d*sum(max(0,k-m) for k in K)>=(m+1)*s+1 and K[0]>m*len(K):
        assert actual==N

check([0,1,2],[3,4,5])
check([0,2,5],[2,6,3])
check([1,2,3,5],[1,4,3,6])
for d in (1,2,3):
    for K in ([6,3],[11,6],[18,10]):
        rank(2,6,K,d)

