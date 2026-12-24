"""Exact tests of the homogeneous power construction."""
from flint import fmpq, fmpz_mat, fmpz_poly
from math import comb, factorial, lcm, gcd


def check(n,D,m):
    Q=fmpz_poly([factorial(i)*comb(n,i)**2 for i in range(n+1)])
    R=Q.derivative()*fmpz_poly([0,1])
    basis=[(j,b) for j in range(D+1) for b in range(D-j+1)]
    h,k=D+1,len(basis)
    L=(k*(m+1)-1)//h
    H=lcm(*range(1,(D+1)*n+1))**D
    A={(j,l):comb(j,l)*Q**(j-l)*R**l for j in range(D+1) for l in range(j+1)}
    mat=fmpz_mat(h*L,k*(m+1))
    for i in range(m+1):
        for col,(j,b) in enumerate(basis):
            for l in range(j+1):
                for x,c in enumerate(A[j,l].coeffs()):
                    v=fmpq(H*factorial(i)*c,factorial(i+x))
                    assert v.q==1
                    if x+i<L:
                        mat[(i+x)*h+b+l,i*k+col]=v.p
    ker,dim=mat.nullspace()
    assert dim>0
    row={(j,b,i):factorial(i)*sum((a+1)*ker[k*i+col,a] for a in range(dim))
         for i in range(m+1) for col,(j,b) in enumerate(basis)}
    rows=[]
    tests=[(1,0),(0,1),(2,-3)]
    for step in range(k*m+k*(k-1)//2-h*L+k):
        vals={idx:0 for idx in basis}
        nxt={}
        S=[fmpz_poly() for _ in range(h)]
        def add(j,b,i,y):
            if y:
                nxt[j,b,i]=nxt.get((j,b,i),0)+y
        for (j,b,i),y in row.items():
            if not y:
                continue
            vals[j,b]+=y
            for l in range(j+1):
                S[b+l]+=y*A[j,l].left_shift(i)
            add(j,b,i+1,(i-2*n*b)*y)
            add(j,b,i,-b*y)
            add(j,b+1,i+1,n*n*(D-j-b)*y)
            add(j,b-1,i+1,-b*y)
        for p in S:
            assert all(p[i]==0 for i in range(L))
            assert H*p(1)%factorial(L)==0
        rows.append(list(vals.values()))
        for u,v in tests:
            x=int(u*Q(1)+v*R(1))
            block=[sum(vals[j,b]*u**(D-j-b)*v**b for b in range(D-j+1))
                   for j in range(h)]
            assert sum(block[j]*x**j for j in range(h))==sum(
                S[b](1)*u**(D-b)*v**b for b in range(h))
            assert H*block[0]%gcd(x,factorial(L))==0
        if len(rows)>=k and fmpz_mat(rows).rank()==k:
            print(n,D,m,L,k,step,flush=True)
            return
        row=nxt
    raise AssertionError('deficient rank')


for D in (1,2,3,4):
    for m in (3,5,7):
        check(m+4,D,m)
