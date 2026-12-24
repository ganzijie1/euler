from math import comb,log,lcm,gcd,ceil
from flint import fmpz_mat
from fractions import Fraction

def exp_rational(x):
    term=Fraction(1)
    value=term
    for j in range(1,32):
        term=term*x/j
        value+=term
    assert 0<x<=2
    return value,value+term

def verified_window(N):
    lo,hi=exp_rational(Fraction(33,25))
    low,high=lo**N,hi**N
    pairs=[]
    for n in range((3*N+3)//4,N+1):
        for m in range(1,n):
            q=Fraction((n+m)**(n+m),(n-m)**(n-m)*m**(2*m))
            if q>=high:pairs.append((n,m))
            else:assert q<low
    return pairs
def eta(x):return (1+x)*log(1+x)-(1-x)*log(1-x)-2*x*log(x)
def win(N,a=.75,lam=1.32):
    m0=ceil(a*N)
    ps=[p for p in range(2,2*N+2) if all(p%q for q in range(2,p))]
    def v(j,p):
        s=0
        while not j%p:
            j//=p
            s+=1
        return s
    V=[[v(i,p) for p in ps] for i in range(1,2*N+2)]
    d=lcm(*range(m0+1,N+1))
    rows=[]
    I=[]
    A=0
    for n in range(m0,N+1):
        if n>m0:A+=d//n
        R=[(-1)**(j+n)*comb(n,j)*comb(n+j,j) for j in range(n+1)]
        for m in range(1,n):
            if n*eta(m/n)<lam*N:continue
            I.append((n,m))
            rows.append([sum(r*z for r,z in zip(R,col)) for col in zip(*V[m:m+n+1])]+[1,A])
    if a==.75 and lam==1.32:
        assert I==verified_window(N)
    return I,d,fmpz_mat(rows)
def reduceN(N,a=.75,lam=1.32):
 I,d,A=win(N,a,lam)
 h=A.ncols()-2
 M=fmpz_mat([[int(v)*2**(6*N) for v in r[:h]]+[int(i==j) for j in range(len(I))] for i,r in enumerate(A.tolist())])
 Z=M.lll()
 S=[]
 for row in Z.tolist():
    if any(row[:h]):continue
    c=row[h:]
    s=sum(map(int,c))
    t=sum(int(b*A[i,h+1]) for i,b in enumerate(c))
    if s or t:S.append((sum(abs(int(b)) for b in c),s,t,c))
 S.sort()
 if not S:return print(N,'none')
 z,u,v,c0=S[0]
 Y=next(((w,x,y,c) for w,x,y,c in S if x*v!=u*y),None)
 for w,x,y,c in (S[0],Y):
    assert (fmpz_mat([c])*A).tolist()[0]==[0]*h+[x,y]
 print(N,len(I),len(S),round(log(z)/N,3),round(log(Y[0])/N,3) if Y else None,'det',abs(Y[1]*v-Y[2]*u) if Y else None,flush=True)

if __name__=='__main__':
 import sys
 for n in sys.argv[1:]:reduceN(int(n))
