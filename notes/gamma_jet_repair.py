"""Upward rounding with a growing order of vanishing at zero."""
from math import gcd, isqrt, lcm, log, prod
from flint import fmpq as Q


def check(m, absorb=False, normalize=False, full=False):
    assert m % 20 == 0 and m >= 20
    if full:
        assert normalize
    h = 7*m//10 if full else isqrt(m)
    X = [i*(i+1) for i in range(2*m+1)]
    R = [2*Q.harmonic(i)-Q.harmonic(x) for i,x in enumerate(X)]
    anchors = range(1,h+2)
    grid = range(m,2*m+1)
    nodes = range(h+2,2*m+1)
    def residue(i,I):
        return Q((-X[i])**h,prod(X[j]-X[i] for j in I if i!=j))
    a = {i:residue(i,anchors) for i in anchors}
    A = sum(a[i]*R[i] for i in anchors)
    K = {i:residue(i,anchors)*R[i]+sum(a[j]*R[j]/(X[i]-X[j])
                                      for j in anchors) for i in nodes}
    l = 3*m//10
    w = {i:Q(X[i]**(m-l)*(X[i]+7*m*m//100)**l,
             prod(X[i]-X[j] for j in grid if j!=i)) for i in grid}
    Y = sum(w[i]*R[i] for i in grid)
    if full:
        assert all(K[i]>0 for i in nodes)
        i = nodes[0]
        for T0 in (1, 97, 1<<(7*m), 1<<(8*m), int(Y.q)):
            target = Q((T0*Y).ceil(),T0)
            delta = (target-Y)/K[i]
            assert delta>=0
            u = dict(w)
            for j in anchors:
                u[j] = delta*a[j]/(X[i]-X[j])
            u[i] = delta*residue(i,anchors)
            assert sum(u.values())==1
            assert sum(v*R[j] for j,v in u.items())==target
            for k in range(1,h+1):
                assert sum(v/X[j]**k for j,v in u.items())==0
    b = {i:w.get(i,0)/residue(i,anchors) for i in nodes}
    assert A+sum(b[i]*K[i] for i in nodes)==Y
    scale = {i:1 for i in nodes}
    if normalize:
        assert absorb
        last = max(i for i in nodes if K[i])
        for i in nodes:
            scale[i] = abs(int(K[i].p)) or 1
        scale[last] *= int(A.q)
        for i in nodes:
            K[i] /= scale[i]
            b[i] *= scale[i]
    L = {h+1:1}
    for i in nodes:
        L[i] = lcm(L[i-1],int(K[i].q))
    W = sum(L[i]//L[i-1] for i in nodes)
    T = int(A.q)*(1<<(9*m+W.bit_length()))
    if absorb:
        missing = int(A.q)//gcd(int(A.q),L[2*m])
        from sympy import primerange
        for p in primerange(2*h+4,min(X[h+1],2*m-1)+1):
            assert int(K[p+1].q)%(p**3)==0 and missing%p!=0
        cost = sum(abs(K[i])*(L[i]//L[i-1]) for i in nodes)
        if normalize:
            assert missing==1 and cost<2*m
        threshold = int((cost*(1<<(8*m))/missing).floor())
        T = missing << threshold.bit_length()
    c = {i:int((T*b[i]).ceil()) for i in nodes}
    S = T*A+sum(c[i]*K[i] for i in nodes)
    for i in reversed(nodes):
        r = L[i]//L[i-1]
        assert (L[i]*S).q==1
        t = -int(L[i]*S)*pow(int(L[i]*K[i]),-1,r)%r
        c[i] += t
        S += t*K[i]
        assert 0<=c[i]-T*b[i]<r
    Z = S/T
    bits = (8 if absorb else 9)*m
    assert S.q==1 and T%int(Z.q)==0 and abs(Z-Y)<Q(1,1<<bits)
    weights = {j:a[j]*(1+sum(Q(c[i],T*scale[i]*(X[i]-X[j])) for i in nodes))
               for j in anchors}
    weights.update({i:residue(i,anchors)*c[i]/(T*scale[i]) for i in nodes})
    assert sum(weights.values())==1 and sum(v*R[i] for i,v in weights.items())==Z
    for k in range(1,h+1):
        assert sum(v/X[i]**k for i,v in weights.items())==0
    if absorb:
        return m,h,log(int(Z.q))/m,missing
    return m,h,log(int(Z.q))/m


if __name__ == "__main__":
    print(check(20,True,True,True))
    for m in (20,40,60,80):
        print(check(m),check(m,True),check(m,True,True))
