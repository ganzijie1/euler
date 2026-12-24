from fractions import Fraction
from flint import fmpz_mat
from math import comb,log,lcm

def win(N):
    D=lcm(*range(1,N+1))
    ps=[p for p in range(2,2*N+2) if all(p%q for q in range(2,p))]
    factors=[[] for _ in range(2*N+2)]
    for i,p in enumerate(ps):
        q=p
        while q<=2*N+1:
            for j in range(q,2*N+2,q):factors[j].append(i)
            q*=p
    I=[]
    H=sum(D//j for j in range(1,N+1))
    rows=[]
    for m in range(N+1):
        if m:H+=D//m
        r=[(-1)**j*comb(m,j)*comb(N+m-j,m) for j in range(m+1)]
        row=[0]*len(ps)
        for j,z in enumerate(r):
            for i in factors[N-j+1]:row[i]+=z
        u=sum(Fraction(2*z,2*(N-j)+1) for j,z in enumerate(r))*(-1)**m
        def C(n):
            return Fraction((N+1)*comb(N+1-n,m),n*comb(n+m,m))
        d=6*(C(1)-2*C(2)+C(4))
        assert u>0 and d>0
        I.append(d/u)
        rows.append(row+[1,H])
    L=lcm(*(v.denominator for v in I))
    return L,D,fmpz_mat(rows),fmpz_mat([[int(v*L)*z for z in r] for r,v in zip(rows,I)])


def bounds(N):
 L,D,A,B=win(N)
 H=A.transpose()*B
 idx=[next(i for i,b in enumerate(r) if b) for r in H.rref()[0].tolist() if any(r)]
 assert idx[-2:]==[A.ncols()-2,A.ncols()-1]
 rows=H.tolist()
 M=fmpz_mat([[rows[i][j] for i in idx] for j in idx])
 m=M.nrows()
 Z=fmpz_mat([[int(i==j)*(D if j==m-1 else 1) for j in (m-2,m-1)] for i in range(m)])
 G=Z.transpose()*M.solve(Z)
 a,b,_,c=G.entries()
 denom=int(a.denom()*b.denom()*c.denom())
 a,b,c=(int(x*denom) for x in (a,b,c))
 assert a*c>b*b
 norm=c
 e=(1,0)
 f=(0,1)
 while True:
    if a>c:a,c,e,f=c,a,f,e
    k=(2*b+a)//(2*a)
    if k==0:break
    f=tuple(y-k*x for x,y in zip(e,f))
    c,b=c-2*k*b+k*k*a,b-k*a
 assert a<=c and abs(2*b)<=a
 return Fraction(c,norm),Fraction(norm*L,denom),e,f
if __name__=='__main__':
 import sys
 last=None
 old=None
 up=[]
 same=[]
 for N in range(3,int(sys.argv[1])+1):
    c,norm,e,f=bounds(N)
    if last:
        if c*10**14>=last*9999999**2:up.append(N)
        if abs(e[0])==abs(old[0]):same.append(N)
    if N<=12 or N%16==0:print(N,float(norm)**0.5,(float(c/last)**0.5 if last else None),e,f,flush=True)
    last=c
    old=e
 print('failed steps ending at',up)
 print('same denominator',len(same))
