from fractions import Fraction as Q
from math import factorial,comb
from sympy import primitive_root

def val(x,p):
    if not x:
        return 10**6
    u,v=x.numerator,x.denominator
    r=0
    while u%p==0:
        u//=p
        r+=1
    while v%p==0:
        v//=p
        r-=1
    return r

def check(p,limit):
    e=p-1
    g=int(primitive_root(p*p))
    def M(k):
        return Q(3*factorial(k+2),2*(3+2*k))
    def f(j):
        return j+val(factorial(j),p)
    a=(-3*pow(2,-1,p))%p
    # Newton interpolation at 1 (multiplicity two), 1/g and g,...,g^n
    z=[Q(1),Q(1)]+[Q(g)**k for k in range(-1,limit+1) if k]
    table=[Q(1),Q(1)]+[M(k) for k in range(-1,limit+1) if k]
    idx=[]
    for j in range(len(z)):
        idx.append(-val(table[j],p))
        for i in range(len(z)-1,j,-1):
            table[i]=(table[i]-table[i-1])/(z[i]-z[i-j-1]) if i!=1 else Q(0)
    # Integral finite expansion for log(1+p*i) to excess precision
    deg=limit//e
    logs=[sum(Q((-1)**(k-1)*(p*i)**k,k) for k in range(1,3*deg+12)) for i in range(deg+1)]
    h=Q(0)
    trace=[h]
    poly=[Q(1)]
    for j in range(1,deg+1):
        new=[Q(0)]*(j+1)
        for k,c in enumerate(poly):
            new[k+1]+=c/(p*j)
            new[k]-=c*Q(1+p*(j-1),p*j)
        poly=new
        bj=sum((-1)**(j-i)*comb(j,i)*logs[i] for i in range(j+1))
        h+=bj*sum(c*M(k*e) for k,c in enumerate(poly))
        trace.append(h)
    for n in range(limit+1):
        s,t=divmod(n,e)
        expected=max(f(s)+(t>=a),f(s+(t==e-1)),f(s)+1-val(trace[s],p))
        assert expected==max(idx[:n+3]),(p,n,expected,max(idx[:n+3]))
    print(p,limit+1)

for prime in [7,11,13,17,19]:
    check(prime,100)
