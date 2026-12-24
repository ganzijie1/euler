"""Finite certificates with exact rational arithmetic. No input value of gamma."""
from collections import defaultdict
from functools import cache
from flint import fmpq as Q, fmpz as Z
from check_gamma_harmonic_sharp import E, fourth


@cache
def h(j):
    return Q.harmonic(j)-Q(1,2*j)


def centered(x):
    return x-(x+Q(1,2)).floor()


def construct(J, mass=None):
    w = defaultdict(int)
    def put(terms, c):
        for n,a in terms:
            w[n] += int(c)*a

    # The mass parameter is chosen by exact comparison of rational numbers.
    u = 2*h(J)-h(J*J)
    v = h(2*J)-h(J)
    b = mass or min(range(1,J+1), key=lambda i: abs(centered(i*u+v)))
    put([(J,2),(J*J,-1)], b)
    if mass is None:
        put([(2*J,1),(J,-1)], 1)
    else:
        v = 0
    x = -centered(b*u+v)
    def step(terms, val, cap):
        nonlocal x
        c = max(-cap,min(cap,int((x/val+Q(1,2)).floor())))
        put(terms,c)
        x -= c*val

    for t in range(J,2*J+1):
        terms = [(t,1),(6*t,1),(2*t,-1),(3*t,-1)]
        step(terms,sum(c*h(n) for n,c in terms),128)
    for n in range(J+1,4*J):
        step(E(n),Q(1,4*n*(n-1)*(2*n-1)),8)
    used = set()
    while x.q % 2 == 0:
        j = int(x.q & -x.q).bit_length()-1
        d = max(j-2,1)
        n = ((10*J >> d)+1 | 1) << d
        while n in used:
            n += 2 << d
        used.add(n)
        c = (1 if x>0 else -1)*2**(d+2-j)
        put(E(n),c)
        x -= Q(c,4*n*(n-1)*(2*n-1))

    for k in range(J|1,3*J,2):
        step(fourth(k),Q(1,k**4),4)
    factors = [(int(p),int(e)) for p,e in x.q.factor()]
    t = 1
    while t<4*J or any(t<3*p**((e+3)//4) for p,e in factors):
        t *= 3
    def digits(a,n):
        nonlocal x
        x -= Q(a,n**4)
        while a:
            a,r = divmod(a+40,81)
            assert n>J
            put(fourth(n),r-40)
            if a:
                assert n%3==0
                n //= 3
    for p,e in factors:
        if p==3:
            continue
        q = p**((e+3)//4)
        y = x*(t*q)**4
        z = int(y.p)*pow(int(y.q),-1,q**4) % q**4
        if x<0 and z:
            z -= q**4
        digits(z,t*q)
    assert (x*t**4).q==1
    digits(int(x*t**4),t)
    assert x==0
    return b,{n:c for n,c in w.items() if c}


def verify(J,b,w,product=2):
    assert min(w)>=J and 0<b<=J and sum(w.values())==b
    assert max(map(abs,w.values()))<=1200
    def tree(values):
        while len(values)>1:
            values=[values[i]*values[i+1] for i in range(0,len(values)-1,2)]+(values[-1:] if len(values)%2 else [])
        return values[0]
    assert tree([Z(n)**c for n,c in w.items() if c>0])==product*tree([Z(n)**(-c) for n,c in w.items() if c<0])
    # Sum by parts using only intervals with nonzero suffix weights.
    total = Q(0)
    remaining = b
    last = 1
    total += Q(b,2)
    for n,c in sorted(w.items()):
        if remaining:
            if n-last<10:
                total += remaining*sum(Q(1,2*i)+Q(1,2*i+2) for i in range(last,n))
            else:
                assert n<=max(J*J,12*J)
                total += remaining*(h(n)-h(last))
        remaining -= c
        last = n
    assert remaining==0 and total.q==1, str(centered(total))[:200]
    print(J,b,len(w),max(map(abs,w.values())),max(w),total,flush=True)
    return int(total)


if __name__=='__main__':
    print('J b support height largest_index integer')
    for J in (10,16,24,32,48,64,96,128):
        verify(J,*construct(J))
