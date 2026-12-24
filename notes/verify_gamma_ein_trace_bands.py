"""Modular contributions from several prime intervals, verified by exact fractions."""
from math import factorial, isqrt, log
from verify_gamma_ein_trace import block


def check(n,b):
    a = b-1
    end = b*(n+2)
    rationals = list(block(n,b))+list(block(n+1,b))
    hits = [0.]*len(rationals)
    counts = []
    for h in range(1,b-1):
        tested = 0
        for p in range(end//(a*(h+1))+1,(n-1)//h+1):
            if any(p%d==0 for d in range(2,isqrt(p)+1)):
                continue
            inv = [1]
            harm = [0]
            for i in range(1,p):
                inv.append(inv[-1]*pow(i,-1,p)%p)
                harm.append((harm[-1]+pow(i,-1,p))%p)
            def coeff(t):
                return sum(inv[u]*inv[(t-a*u)//b] for u in range((-t)%b,t//a+1,b))%p
            if not b*harm[h]%p:
                continue
            tested += 1
            w = []
            for j,r in enumerate(rationals):
                M = b*n+j
                v = sum((b*harm[i]-a*harm[h-i])*inv[i]*inv[h-i]*coeff(M-(b*h-i)*p)
                        for i in range(h+1))%p
                w.append(v)
                if j>=b:
                    assert (M*v-a*w[j-a]-b*w[j-b])%p==0
                if v:
                    assert r.denominator%p==0
                    hits[j]+=log(p)
            assert any(w[:b])
        counts.append(tested)
    print(n,b,counts,round(min(hits)/n,5),round(max(hits)/n,5))


if __name__=='__main__':
    for n,b in [(300,6),(600,7),(1000,8),(1600,9)]:
        check(n,b)
