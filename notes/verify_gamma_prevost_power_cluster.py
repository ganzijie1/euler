from fractions import Fraction as F
from math import prod,lcm,gcd,comb,factorial
from sympy import factorint,bernoulli
from collections import defaultdict

def integer_solution(T,m):
    k=m+1
    W=4*k*k
    def local(I):
        a={i:F(i**m,prod(i-j for j in I if i!=j)) for i in I}
        d=lcm(*(x.denominator for x in a.values()))
        return d, {i:int(x*d) for i,x in a.items()}
    g,w=local(range(T,T+k))
    for p in factorint(g):
        e=0
        while p**(e+1)<=k:e+=1
        I=[]
        for h in range(e+1):
            used=set()
            for a in range(1,k//p**(e-h)+1):
                if a%p==0:continue
                n=next(n for n in range(T,T+W) if n%p**h==0 and (n//p**h-a)%p**h==0 and n//p**h%p and n//p**h%p**(h+1) not in used)
                used.add(n//p**h%p**(h+1))
                I.append(n)
        assert len(I)==k
        d,v=local(I)
        assert d%p
        b=gcd(g,d)
        y=pow(d//b,-1,g//b)
        x=(b-y*d)//g
        w={n:x*w.get(n,0)+y*v.get(n,0) for n in w.keys()|v.keys()}
        g=b
    assert g==1
    t=[F(w.get(T+i,0),(T+i)**m) for i in range(W)]
    for j in range(k):t[j]-=F((-1)**j*comb(m,j),factorial(m))
    for i in range(W-k):
        z=t[i]
        delta=1-z.numerator//z.denominator
        for j in range(k+1):
            v=(-1)**j*comb(k,j)
            t[i+j]-=v*z
            n=T+i+j
            w[n]=w.get(n,0)+delta*v*n**m
    assert not any(t)
    assert sum(w.values())==1
    return w

def test(m):
    eta={524288:-132,531441:-95,497664:228}
    # third point 2^(19-8)*3^5
    T=min(eta)
    w=integer_solution(T,m)
    vals=defaultdict(int)
    for n,a in eta.items():
        for p,e in factorint(n).items():vals[p]+=a*e
    assert sum(eta.values())==1 and not any(vals.values())
    def moment(c,q):return sum(F(a,n**q) for n,a in c.items())
    def cm(q):
        W=moment(w,q)
        return W*(2*moment(eta,q)-W)
    assert cm(0)==1 and not any(cm(q) for q in range(1,m+1))
    z=m+2
    def term(q):return F(bernoulli(q))*cm(q)/q
    first=term(z)
    if m>=8:assert first*(-1)**(z//2)>0
    rest=sum(abs(term(q)) for q in range(z+2,3*m+1,2))
    mass=sum(map(abs,w.values()))
    total=mass*(mass+2*sum(map(abs,eta.values())))
    q=3*m+2
    rest+=abs(F(bernoulli(q)))*total/(q*T**(2*q))
    assert rest<abs(first)
    print(m,len(w),total.bit_length(),(abs(first)//rest).bit_length(),first>0,flush=True)
for m in [2,4,6,8,10,12,14,16]:test(m)
