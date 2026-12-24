from collections import defaultdict
from fractions import Fraction
from math import factorial, comb, gcd, prod
from sympy import factorint, nextprime
from flint import fmpz_poly as Poly

def check(Q,K):
    qs=[p**e for p,e in factorint(Q).items()]
    delta=prod(Poly([1]*q) for q in qs)
    X=Poly([0,1])
    R=((X-1)*delta)**K
    M=R.degree()
    m=int(nextprime(20*M))
    L=Q**K
    f=factorial(K-1)
    while (g:=gcd(Q,f))>1:
        L*=g
        f//=g
    F=delta**K
    jet=[sum(int(x)*comb(m+i,r) for i,x in enumerate(F)) for r in range(K)]
    inv=[]
    for i in range(K):
        v=Fraction((L if i==0 else 0)-sum(jet[r]*inv[i-r] for r in range(1,i+1)),jet[0])
        assert v.denominator==1
        inv.append(int(v))
    A=F*sum(x*(X-1)**i for i,x in enumerate(inv))
    E=defaultdict(int)
    logs=defaultdict(int)
    w=2**(m.bit_length()-1)
    for i,x in enumerate(A):
        E[m*(m+i)]+=int(x)
        for a in (m,m+i):
            for j in range(w,2*w): logs[j]+=int(x)*(m.bit_length()-1)
            for j in range(w,a): logs[j]+=int(x)
    power=Poly([1])
    for h in range(1,2*m+1):
        power=(power-power[0]*R).right_shift(1)
        for j in range(m*m//(h+1)+1,m*m//h+1):
            if j not in logs:continue
            for i,y in enumerate(power):
                E[(i+h)*j]+=logs[j]*int(y)
                E[(i+h)*(j+1)]-=logs[j]*int(y)
    mass=2**(M+1)*(((16*M)**K+factorial(K)-1)//factorial(K))*sum(map(abs,E.values()))
    for i,y in enumerate(R):
        for j,v in ((m-10*M,1),(m+10*M,1),(m+1,-2)):
            E[(i+m)*j]+=mass*v*int(y)
    val=defaultdict(int)
    for a,x in E.items():
        assert abs(a-m*m)<=12*m*M
        for p,e in factorint(a).items():val[p]+=e*x
    assert not any(val.values())
    for q in qs:
        for k in range(K):
            u=[0]*q
            for a,x in E.items():u[a%q]+=x*a**k
            assert u==[0 if k else L//q]*q
    assert sum((-1)**a*x*a**K for a,x in E.items())<0
    return len(E)
if __name__=='__main__':
    for Q in (2,6,12,30,60,210,2310):
        for K in (2,4):
            print(Q,K,check(Q,K),flush=True)
