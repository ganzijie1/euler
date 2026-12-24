from math import gcd
def v(x,p,h):
    if x==0: return h
    t=0
    while x%p==0:
        t+=1
        x//=p
    return t
def solve(p,m,L):
    pivots=[]
    h=1
    while p**(h+1)<=m:h+=1
    mod=p**h
    coeff=[]
    for i in range(1,m+1):
        e=v(i,p,h)
        coeff.append(mod//p**e*pow(i//p**e,-1,mod)%mod)
    rows=[coeff[j::-1]+[0]*(m-1-j) for j in range(p-1,m)]
    for i in range(p,(m-1)//p+1,p):
        row=[0]*m
        row[i*p]=mod//p**v(i,p,h) if i*p<m else 0
        row[i]=-row[i*p]
        rows.append(row)
    for j in range(m-1,0,-1):
        if not rows:break
        i=min(range(len(rows)),key=lambda i:v(rows[i][j],p,h))
        d=v(rows[i][j],p,h)
        if d==h:continue
        a=rows.pop(i)
        pivots.append((j,a,d))
        inv=pow(a[j]//p**d,-1,mod)
        for r in rows:
            u=r[j]//p**d*inv%mod
            if u:r[:j]=[(x-u*y)%mod for x,y in zip(r[:j],a[:j])]
        if d:rows.append([x*(mod//p**d)%mod for x in a])
    assert all(r[0]*L%mod==0 for r in rows)
    q=[L]+[0]*(m-1)
    for j,row,d in reversed(pivots):
        y=-sum(a*b for a,b in zip(row[:j],q))
        assert y%p**d==0
        q[j]=y//p**d*pow(row[j]//p**d,-1,mod)%mod
    return mod,q

from math import comb,lcm
from sympy import primerange
from fractions import Fraction as F
from flint import arb,ctx

def build(m):
    L=1
    for p in primerange(2,m+1):
        L*=p
        t=(2*p-1)*p
        while t<=m:
            L*=p
            t*=p
    Q=[L]+[0]*(m-1)
    d=1
    for p in primerange(2,m+1):
        mod,q=solve(p,m,L)
        inv=pow(d,-1,mod)
        for i in range(1,m):
            Q[i]+=d*((q[i]-Q[i])*inv%mod)
        d*=mod
    for i in range(1,m):
        if Q[i]>d//2: Q[i]-=d
    G=[sum(Q[j]*(d//(i+1-j)) for j in range(i+1)) for i in range(m)]
    assert all(x%d==0 for x in G)
    G=[x//d for x in G]
    c=[0]*(2*m-1)
    def W(n):return sum(a*c[a-1] for a in range(1,n+1) if n%a==0)
    for j in range(1,m):
        r=lcm(*range(1,(m-1)//j+1))
        val=0
        for p in primerange(2,(m-1)//j+1):
            pp=p
            while pp*p*j<m: pp*=p
            u=Q[j*pp]+L-W(j)
            assert u%gcd(j,pp)==0
            a=j
            while a%p==0:a//=p
            val+=((u//(j//a))*pow(a*(r//pp),-1,pp)%pp)*(r//pp)
        c[j-1]=(val+r//2)%r-r//2
    def trunc(c):
        return [(-1)**j*sum(comb(a,j)*c[a] for a in range(j,len(c))) for j in range(m)]
    diff=[x-y for x,y in zip(G,trunc(c))]
    rem=[sum(comb(m+j-i-2,j-i)*diff[i] for i in range(j+1)) for j in range(m)]
    c[m-1:]=trunc(rem)
    assert trunc(c)==G and sum(c)==L
    vals=[]
    for j in range(1,m):
        v=W(j)-L-Q[j]
        assert v%j==0,(m,j,v)
        vals.append(v//j)
    return L,c,sum(vals)
if __name__=='__main__':
    ctx.prec=512
    for m in range(2,65):
        L,c,z=build(m)
        if m%8==0:
            print(m,L.bit_length(),max(abs(a) for a in c).bit_length(),float(arb(z)/L-arb.const_euler()))

