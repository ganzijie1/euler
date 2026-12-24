from fractions import Fraction as F
from math import factorial as fac
from sympy import bernoulli
from flint import fmpq as Q, fmpq_series as S, ctx

def mod(value,m):
    return value.numerator*pow(value.denominator,-1,m)%m

def val(x,p):
    v=0
    if not x: return 10000
    while x.p%p**(v+1)==0: v+=1
    while v<=0 and x.q%p**(1-v)==0: v-=1
    return v

def scale(p,a,K):
    s=sum(F(bernoulli(j,0))*(-1)**(j-1)*(F(p,a)**j+F(p,p-a)**j)/j for j in range(1,2*K))
    t=mod(s,p**K)
    assert t%p==0
    return mod(a*(p-a)*sum(F(t**j,fac(j)) for j in range(2*K)),p**K)

N=56
ctx.cap=N+2
x=S([0,1])
h=[Q(0)]
for i in range(1,N+2):h.append(h[-1]+Q(1,i))
A=S([Q(1,fac(i)**2) for i in range(N+2)])
B=S([h[i]/fac(i)**2 for i in range(N+2)])
Z=(x*(-2*B/A).exp()).reversion()
for p in [5,7,11]:
    for a in range(1,(p+1)//2):
        c=scale(p,a,100)
        coeff=[Q(1)]
        for i in range(N+1):
            coeff.append(coeff[-1]*(p*i+a)*(p*i+p-a)/(i+1)**2)
        derivative=1/((1-p*p*x)*S(coeff)**2)
        U=x*S([0]+[derivative[i]/i for i in range(1,N+1)]).exp()
        scores=[]
        for t in [c,c*(1+p),2*c]:
            G=S([0]+[Z[i]*t**(i-1) for i in range(1,N+2)])(U)
            scores.append((val(G[p+1],p),min(val(G[i],p) for i in range(30,N+1))))
        assert scores[0][1]>0
        assert scores[1][0]==-1
        assert scores[2][0]==-3
        print(p,a,scores)
