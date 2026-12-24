from verify_gamma_prevost_lift import exp_rational,Fraction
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
        for l in range(m+1):
            ratio=(N+l)**(N+l)//(l**l*(m-l)**(m-l)*(N-m+l)**(N-m+l))
            shift=ratio.bit_length()-1
            row=[0]*len(ps)
            for j,z in enumerate(r):
                for i in factors[N+l-j+1]:row[i]+=z
            I.append((m,l))
            rows.append([v<<shift for v in row+[1,H]])
    return I,D,fmpz_mat(rows)


def bounds(N):
 I,D,A=win(N)
 H=A.transpose()*A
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
 while True:
    if a>c:a,c=c,a
    k=(2*b+a)//(2*a)
    if k==0:break
    c,b=c-2*k*b+k*k*a,b-k*a
 assert a<=c and abs(2*b)<=a
 ok=c*len(I)<denom
 print(N,ok,len(I),round(-log(c/denom*len(I))/2,5),round((log(a)-log(denom))/(2*N),6),round((log(c)-log(denom))/(2*N),6),flush=True)
if __name__=='__main__':
 import sys
 for N in (list(map(int,sys.argv[1:])) or [8,12,16,20,24,32,48,64,80,96,128]):bounds(N)
