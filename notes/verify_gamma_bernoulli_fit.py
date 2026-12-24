from flint import fmpz_mat,fmpq,arb,ctx
from math import comb,lcm
from sympy import primerange
from fractions import Fraction


def fit(N):
    primes=list(primerange(2,3*N+1))
    idx=[[] for i in range(3*N+1)]
    for i,p in enumerate(primes):
        r=p
        while r<=3*N:
            for j in range(r,3*N+1,r):
                idx[j].append(i+1)
            r*=p
    D=2*lcm(*range(1,2*N+2))
    g=[D]+[0]*N
    rows=[]
    rhs=[]
    h=0
    for n in range(1,2*N+1):
        h+=D//n
        m=n//2
        if n%2==0:
            y=comb(2*m,m)
            t=D//(2*m*(2*m+1)*y)
            for j in range(m+1):
                g[j]-=t*y
                y=-y*(m-j)//(m+j+1)
        w=4*m*m*(2*m+1)*comb(n+m,m)*comb(n-1,m) if m else 1
        row=[w*D]+[0]*len(primes)
        for j in range(-m,m+1):
            for i in idx[n+j]:
                row[i]+=g[abs(j)]*w
        rows.append(row)
        rhs.append([w*(h-D//(2*n))])
    A=fmpz_mat(rows)
    U=A.transpose()
    G=U*A
    C=G.solve(U*fmpz_mat(rhs))
    z=C[0,0]
    v=G.solve(fmpz_mat([[1]]+[[0]]*len(primes)))[0,0]
    r=(arb(v)*D*D*2*N).sqrt()
    assert abs(arb(z)-arb.const_euler())<r
    a=Fraction(int(z.p),int(z.q)).limit_denominator(1<<max(1,int(float(-r.log()/arb(2).log())/2)))
    delta=abs(arb(z-fmpq(a.numerator,a.denominator)))
    if N>=16:
        assert (z-fmpq(a.numerator,a.denominator))**2>v*D*D*2*N
    if N==96:
        gap=fmpq(1,10**48*a.denominator)-abs(z-fmpq(a.numerator,a.denominator))
        assert gap>0 and gap**2>v*D*D*2*N
    print(N,float(-r.log()),int(z.q).bit_length(),a,delta>r,
          float(-((delta+r)*a.denominator).log()),flush=True)


if __name__=='__main__':
    ctx.prec=2048
    for n in [8,16,32,64,96]:
        fit(n)
