from fractions import Fraction as F
from math import lcm,log
from sympy import primerange
from check_gamma_ein_shift_meshlocal import valuation


def local(c,p):
    n=len(c)
    e=max(valuation(x.denominator,p) for x in c)
    mod=p**(e+1)
    t=[(int((p**e*x).numerator)*pow((p**e*x).denominator,-1,mod))%mod for x in c]
    rows=[[0]*i+t[:n-i]+[int(i==0)] for i in range(n)]
    length=0
    last=0
    total=0
    for i in range(n):
        v,j=min((valuation(r[i],p),j) for j,r in enumerate(rows[:i+1]))
        if v<e:
            scale=p**(e-v)
            length+=e-v
            inv=pow(rows[j][i]//p**v,-1,scale)
            for k,r in enumerate(rows[:i+1]):
                if j!=k:
                    h=(r[i]//p**v)*inv%scale
                    if h:
                        r[i:]=[(a-h*b)%mod for a,b in zip(r[i:],rows[j][i:])]
            rows[j][i:]=[a*scale%mod for a in rows[j][i:]]
        b=min(valuation(r[-1],p) for r in rows[:i+1])
        assert last<=b<=e
        total+=b
        assert total==length
        m=i+1
        assert p**max(0,m-1-2*b*(p-1))<=(3*m)**(p-1)
        assert 4*(p-1)*(total-m*int(log(m+.01,p)))<=(m+1)**2
        last=b
        yield b


def check(n):
    g=[-F(1)]
    for i in range(1,n+1):
        g.append(-sum(g[i-j]/(j+1) for j in range(1,i+1)))
    c=[g[j]/j for j in range(1,n+1)]
    result=[1]*n
    for p in primerange(n+2):
        vals=list(local(c,p))
        if p<=11:
            print(p,vals[:20],vals[-1],flush=True)
        result=[x*p**j for x,j in zip(result,vals)]
    for m in range(1,n+1):
        if m<=10 or m%25==0:
            print(m,result[m-1] if m<=10 else round(log(result[m-1])/(m*log(m)),6))


if __name__=='__main__':
    check(150)
