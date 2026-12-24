"""Two-dimensional rational quotient metric, using no gamma digits in reduction."""
from math import comb,lcm
from flint import fmpz_mat, fmpq, arb, ctx
from sympy import primerange, factorint


def system(n,h):
    L=lcm(*range(1,n+1))
    H=[0]
    for i in range(1,n+1):
        H.append(H[-1]+L//i)
    factors=[factorint(n+1-i) for i in range(n+1)]
    primes=list(primerange(2,n+2))
    cols=[]
    for k in range(h,n-h+1):
        w=comb(n,k)
        b=dict.fromkeys(primes,0)
        x=comb(n+k,k)
        for j in range(k+1):
            for p,e in factors[j].items():
                b[p]+=e*x
            x=-x*(n-j)*(k-j)//((j+1)*(n+k-j))
        cols.append([w*t for t in b.values()]+[w,w*(H[n]+H[k])])
    M=fmpz_mat(cols)
    rank=M.rank()
    if rank<M.ncols():
        R,_=M.rref()
        keep=[next(j for j in range(M.ncols()) if R[i,j]) for i in range(rank)]
        assert keep[-2:]==[M.ncols()-2,M.ncols()-1]
        M=fmpz_mat([[col[k] for k in keep] for col in cols])
    T=fmpz_mat([[int(i==rank-2),L*int(i==rank-1)] for i in range(rank)])
    return M,T


def quotient(n,h):
    M,T=system(n,h)
    X=M*(M.transpose()*M).solve(T)
    assert M.transpose()*X==T
    G=X.transpose()*X
    assert G.det()>0
    return G


def reduce(G):
    def ip(u,v):
        return sum(u[i]*v[j]*G[i,j] for i in range(2) for j in range(2))
    a,b=(1,0),(0,1)
    while True:
        if ip(a,a)>ip(b,b):
            a,b=b,a
        if 2*abs(ip(a,b))<=ip(a,a):
            break
        k=int((ip(a,b)/ip(a,a)+fmpq(1,2)).floor())
        b=tuple(y-k*x for x,y in zip(a,b))
    assert abs(a[0]*b[1]-a[1]*b[0])==1
    return [(v,ip(v,v)) for v in (a,b)]


def check(n,h):
    G=quotient(n,h)
    pair=reduce(G)
    for (s,a),u in pair:
        assert abs(s*arb.const_euler()-a)*(n+1)<arb(u).sqrt()
    print(n,h,[v for v,_ in pair],[float(arb(u).log()/2/n) for v,u in pair],
          float(arb(G.det()).log()/2/n),flush=True)


if __name__=="__main__":
    ctx.prec=2048
    for n in (24,48,96,144,192,256):
        check(n,1)
