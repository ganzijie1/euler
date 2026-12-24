from flint import fmpq, fmpz_mat, fmpq_mat, arb, ctx
from math import comb
from sympy import factorint, isprime

def basis(n, full=False):
    assert not full
    rows=[]
    for a in range(1,n+1):
        if isprime(a):
            continue
        row=[0]*n
        row[a-1]=1
        for p,k in factorint(a).items():
            row[p-1]=-k
        rows.append(row)
    d=len(rows)
    Z=fmpz_mat(rows)*fmpz_mat([[(-1)**j*comb(i,j) for j in range(n)] for i in range(n)])
    A=fmpq_mat([[fmpq(1,j-i+1) if j>=i else 0 for j in range(n)] for i in range(n)])
    Q=Z*A.inv()
    U=fmpq_mat([[Q[i,j]/j for j in range(1,n)] for i in range(d)])
    S=U*fmpz_mat([[1]]*(n-1))
    W=fmpz_mat([[comb(2*(n-i),n-i+j)*4**i for j in range(n+1)] for i in range(n)])
    from time import perf_counter
    start=perf_counter()
    F=Z*W
    Y=fmpz_mat([[int(i==j) for i in range(d)] for j in range(d)])
    for r in range(2*n,0,-32):
        aux=fmpz_mat([row+[int(i==j)<<r for j in range(d)] for i,row in enumerate(F.tolist())])
        _,V=aux.lll(transform=True,delta=.78)
        F=V*F
        Y=V*Y
    print('real',n,perf_counter()-start,flush=True)
    while True:
        B,h=(Y*S).transpose().numer_denom()
        h=int(h)
        if h==1: break
        m=1
        for p in range(2,n+1):
            while h%(m*p)==0 and m*p<2**28: m*=p
        assert m>1
        H=fmpz_mat([[int(x)%m for x in B.tolist()[0]]]+[[int(i==j)*m for j in range(d)] for i in range(d)]).hnf()
        T,k=(fmpz_mat(H.tolist()[:d]).inv().transpose()*m).numer_denom()
        assert k==1
        F,V=(T*F).lll(transform=True,delta=.8 if h!=m else .99)
        Y=V*T*Y
    print('full',n,perf_counter()-start,flush=True)
    assert (Y*S).numer_denom()[1]==1
    return F,Y*Z,Y*S,Y*fmpz_mat(rows)


