from flint import arb,ctx,fmpz_poly,fmpz
from fractions import Fraction as Q
from math import factorial
ctx.prec=3900
d=64
S=[1]
t=1
der=[]
twice=[]
M=[]
for k in range(2*d+2):
    if k:
        t=k*t+(-1)**k
    der.append(-2*t*t)
    twice.append(4*factorial(k)*t)
    M.append((sum(j*x for j,x in zip(S,twice))-2-4*2**k,
              sum(j*x for j,x in zip(S,der)),2*(k==0)+4+7*2**k))
    S=[0]+[i*S[i]+S[i-1] for i in range(1,len(S))]+[1]
def cert(X,Y,shift):
    C=[arb(a)+arb(b)*X+arb(c)*Y for a,b,c in M]
    if shift:
        C=[b-3*a for a,b in zip(C,C[1:])]
    p,q,h=[arb(1)],[],arb(1)
    for k in range(d+1):
        A=sum(a*b for a,b in zip(p,C[k:]))
        if A<0:
            v=fmpz_poly([int((a.mid()*2**1800).floor().mid().unique_fmpz()) for a in p])
            u=v*v
            if shift:
                u*=fmpz_poly([-3,1])
            row=tuple(int(sum(u[i]*M[i][j] for i in range(u.degree()+1))) for j in range(3))
            if not row[0]+X*row[1]+Y*row[2]<0: return None
            return row
        if k==d:
            return None
        if not A>0: return None
        b=(sum(a*b for a,b in zip(p,C[k+1:]))/A+(p[-2] if k else 0))
        p,q,h=[a-b*c-A/h*e for a,c,e in zip([0]+p,p+[0],q+[0,0])],p,A
def approx(x):
    return arb(x.numerator)/x.denominator
def cut(poly,r):
    a,b,c=r
    out=[]
    for i,P in enumerate(poly):
        T=poly[i-1]
        f=a+b*P[0]+c*P[1]
        g=a+b*T[0]+c*T[1]
        if f*g<0:
            out.append(tuple((x*g-y*f)/(g-f) for x,y in zip(P,T)))
        if f>=0:
            out.append(P)
    return out
poly=[(Q(x),Q(y)) for x,y in [(2,0),(3,0),(3,1),(2,1)]]
for j in range(46):
    P=tuple(sum(p[i] for p in poly)/len(poly) for i in [0,1])
    if j>=17:
        V=(min if j%2==0 else max)(poly,key=lambda a:a[1])
        P=tuple((a+5*b)/6 for a,b in zip(P,V))
    x,y=map(approx,P)
    row=None
    for dx in [0,arb(1)/2**400,-arb(1)/2**400]:
        trial=cert(x+dx,y,j%2) or cert(x+dx,y,1-j%2)
        if trial and trial[0]+trial[1]*P[0]+trial[2]*P[1]<0:
            row=trial
            break
    if not row:
        continue
    poly=cut(poly,row)
    assert poly
    if j%4==3:
        print(j+1,min(float(p[1]) for p in poly),max(float(p[1]) for p in poly),flush=True)
assert all(Q(2718,1000)<x<Q(27186,10000) and Q(577,1000)<y<Q(577414,10**6) for x,y in poly)
print("Exact rational endpoint checks passed")
