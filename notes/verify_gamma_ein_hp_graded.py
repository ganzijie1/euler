"""Exact tests for the graded finite-sum construction."""
from math import factorial, comb, lcm
from flint import fmpq, fmpz_mat


def check(n, m, d, prime, shift=False, extra=0):
    s = n - prime
    assert prime > s and (s > m or extra<0)
    harmonic = [fmpq(0)]
    for j in range(1, n + 1):
        harmonic.append(harmonic[-1] + fmpq(1, j))
    Q = [comb(n, j)**2 * factorial(j) for j in range(n+1)]
    P = [w*(2*harmonic[n-j]-harmonic[j]) for j,w in enumerate(Q)]
    star = [p-fmpq(2*w, prime) for p,w in zip(P,Q)]
    assert all(y.q % prime for y in star) and star[-1].p % prime
    assert max(j for j,w in enumerate(Q) if w % prime) == s
    h, k = d+2, 3*d+4
    L = (k*(m+1)-1)//h+extra
    if not shift:
        assert h*L > (2*d+3)*m+(2*d+3)*(2*d+2)//2
    den = lcm(*range(1,n+m+max(extra,0)+2))**2
    def tail(j,a):
        return fmpq((-1)**(j-1)*factorial(j-1)*factorial(n)**2,
                    factorial(n+j)**2)*(-j if a else 1)
    for j in range(1,m+2):
        assert (n+j)**2*tail(j,0)==(1 if j==1 else tail(j-1,1))
    basis = [(a,b) for a in range(3) for b in range(d+1+(a==2))]
    def output(a,b,j,c):
        if a==2:
            yield j,b,c
            return
        for i,w in enumerate(Q):
            if shift:
                yield i+j,b,c*(i*P[i]+w if a else P[i])
                yield i+j,b+1,-c*(i*w if a else w)
                continue
            y = P[i] if a else w
            yield i+j,b,c*y
            yield i+j,b+1,c*(i*y+a*w)
    cols = [(a,b,i) for a,b in basis for i in range(m+1+max(extra,0)*(a==2))]
    mat = fmpz_mat(h*(L-min(extra,0)),len(cols))
    for col,(a,b,i) in enumerate(cols):
        for j,v,y in output(a,b,i,factorial(i)):
            if j<L:
                val = fmpq(y)*den/factorial(j)
                assert val.q==1
                mat[h*j+v,col] = val.p
        for j in range(m+extra+1,m+1):
            val = fmpq(i==j) if a==2 else (-tail(i-j,a) if i>j else fmpq(0))
            val = val*factorial(i)*den**2/factorial(j)
            assert val.q==1
            mat[h*(L+m-j)+b,col]=val.p
    ker, dim = mat.nullspace()
    assert dim > 0
    row = {(a,b,i):ker[j,0]*factorial(i)
           for j,(a,b,i) in enumerate(cols)}
    full, proj = [], []
    for step in range(k*m+h*extra+k*(k-1)//2-h*L+k):
        coeff = {}
        values = {key:0 for key in basis}
        nxt = {}
        def add(a,b,i,c):
            if c:
                key = a,b,i
                nxt[key] = nxt.get(key,0)+c
        for (a,b,i),c in row.items():
            if not c:
                continue
            values[a,b] += c
            for j,v,y in output(a,b,i,c):
                coeff[j,v] = coeff.get((j,v),0)+y
            if shift:
                add(a,b,i+1,i*c)
                add(a,b-1,i+1,-b*c)
                if a==0:
                    add(1,b,i+1,c)
                elif a==1:
                    add(0,b,i+1,-n*n*c)
                    add(1,b,i,c)
                    add(1,b,i+1,2*n*c)
                    add(2,b,i,-c)
                continue
            deg = d+(a==2)
            add(a,b,i+1,(i-2*n*b)*c)
            add(a,b,i,-b*c)
            add(a,b+1,i+1,n*n*(deg-b)*c)
            add(a,b-1,i+1,-b*c)
            if a==1:
                add(0,b,i+1,-c)
                add(2,b+1,i,-c)
        assert all(j>=L or not y for (j,v),y in coeff.items())
        if extra<0:
            for j in range(m+extra+step+1,m+step+1):
                for b in range(h):
                    assert row.get((2,b,j),0)==sum(
                        row.get((a,b,i),0)*tail(i-j,a)
                        for a in (0,1) for i in range(j+1,m+step+1))
        full.append(list(values.values()))
        if shift:
            u,v,w = [sum(values[a,b]*7**b*12**(d+1-b)
                         for b in range(d+1+(a==2))) for a in range(3)]
            W = [y-fmpq(7*x,12) for y,x in zip(P,Q)]
            value = u*sum(W)+v*(sum(i*y for i,y in enumerate(W))+sum(Q))+w
            assert value == sum(y*7**b*12**(d+1-b) for (j,b),y in coeff.items())
        else:
            u,v,w = [values[a,0] for a in range(3)]
            value = u*sum(Q)+v*sum(P)+w
            assert value == sum(y for (j,b),y in coeff.items() if b==0)
        proj.append([u,v,w])
        assert (value*den/factorial(L)).q==1
        if len(full)>=k and fmpz_mat(full).rank()==k:
            assert fmpz_mat(proj).rank()==3
            print("shift" if shift else "direction",n,m,m+extra,d,L,dim,step)
            return
        row = nxt
    raise AssertionError("rank")


for degree in (1,2,3):
    for args in [(24,10,13),(32,14,17)]:
        check(args[0],args[1],degree,args[2])
        check(args[0],args[1],degree,args[2],True)
        check(args[0],args[1]-2,degree,args[2],True,6)
        check(args[0],args[1]+4,degree,args[2],True,-6)
