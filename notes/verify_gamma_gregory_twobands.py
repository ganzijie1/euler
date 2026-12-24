"""Small-order version. Select a usable support by exact modular tests."""
from collections import Counter
from math import comb, log
from sympy import factorint, primerange
from flint import fmpq as Q
from verify_gamma_gregory_bandlift import red


def vector(*terms):
    v=Counter()
    for i,c in terms:
        v[i]+=c
    return v


def add(v,w,t=1):
    u=v.copy()
    for i,c in w.items():
        u[i]+=t*c
    return Counter({i:c for i,c in u.items() if c})


def moments(v,d):
    return sum(c*i**d for i,c in v.items())


def check(p,cutoff=427,round_last=False):
    assert p%24==11 and p%5==1
    h=[Q(1)]
    for k in range(1,p):
        h.append(-sum(h[k-i]/(i+1) for i in range(1,k+1)))
    A=[Q(0)]
    for m in range(1,p):
        A.append(-sum(h[i]/i for i in range(1,p)))
        h=[h[0]]+[h[i]-h[i-1] for i in range(1,p)]
    def S(v):
        return sum(A[i]*c for i,c in v.items())
    def diff(bs,x,d):
        return vector(*[(b*(x+i),c*(-1)**(d-i)*comb(d,i))
                        for b,c in bs for i in range(d+1)])
    def L(b):
        return diff([(b+1,1),(b,-1)],p//(2*b+1),2)
    K=add(add(L(1),L(1)),L(2),-1)
    assert moments(K,2)==2
    def fix(v):
        assert moments(v,1)==0
        return add(v,K,-moments(v,2)//2)
    j=(p//3).bit_length()-1
    b=2**j
    T=diff([(2,1),(1,-1)],p//3,1)
    v=fix(add(vector((b,p*(j+1)),(2*b,-p*j)),T,p*b*(j-1)))
    D=1
    initial=S(v)
    target=initial
    def candidates(r):
        if 2*r<p:
            for x in range(1,(p-1)//5-2):
                yield diff([(3,9),(4,-16),(5,7)],x,3)
        else:
            for x in range(1,(p-1)//3):
                yield fix(diff([(1,1),(2,-2),(3,1)],x,1))
        if 2*r>p:
            for y in range(1,p,2):
                x,z=(r+y)//2,(r+3*y)//2
                if max(3*x,2*z,3*y)>=p:
                    break
                yield fix(add(vector((2*x,1),(y,-1),(3*x,-1),(z,1),
                                     (2*z,-1),(3*y,1)),T,r))
    def height(w):
        return sum(Q(abs(c),comb(p-2,i-1)) for i,c in w.items())
    primes=list(primerange(cutoff*p//1000+1,p))
    ordered=[]
    for r in primes:
        modulus=r if 2*r>p else r*r
        w=min((u for u in candidates(r) if red(modulus*S(u),r)),
              key=height,default=None)
        assert w is not None,(p,r)
        ordered.append((height(w),r,modulus,w))
    for _,r,modulus,w in sorted(ordered,reverse=True):
        assert all(moments(w,i)==0 for i in range(3))
        def res(q):
            return int(q.p)*pow(int(q.q),-1,modulus)%modulus
        c=-res(modulus*initial)*pow(res(modulus*D*S(w)),-1,modulus)%modulus
        if c>modulus//2:
            c-=modulus
        v=add(v,w,D*c)
        initial+=D*c*S(w)
        D*=modulus
    if round_last:
        steps=[diff([(a+1,1),(a,-1)],x,3) for a in range(2,20)
               for x in [p//(2*a+2)-2] if x>0 and (x+3)*(a+1)<p]
        U=min((u for u in steps if S(u)),key=lambda u:abs(S(u)))
        step=D*S(U)
        assert red(step,p)==0 and all(step.q%r for r in primes)
        ratio=(target-initial)/step
        n=(2*int(ratio.p)+int(ratio.q))//(2*int(ratio.q))
        v=add(v,U,n*D)
        initial+=n*step
        assert 2*abs(initial-target)<=abs(step)
        def ln(y):
            return round(log(abs(int(y.p)))-log(int(y.q)),4) if y else None
        print('log step, before, after',ln(step),ln(ratio*step),ln(initial-target))
    assert S(v)==initial
    assert [moments(v,i) for i in range(3)]==[p,0,0]
    fac=Counter()
    for i,c in v.items():
        for r,e in factorint(i).items():
            fac[r]+=e*c
    assert not any(fac.values())
    assert red(initial,p)==p-1 and all(initial.q%r for r in primes)
    H=height(v)
    print(p,len(primes),len(str(initial.q)),round(log(int(H.p))-log(int(H.q)),4),flush=True)


if __name__=='__main__':
    for prime in [131,251,491]:
        check(prime)
