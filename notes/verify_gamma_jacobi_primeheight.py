"""Hermite correction and conversion into adjacent Jacobi pairs."""
from flint import fmpq as Q, fmpq_mat
from math import comb, lcm, log, gcd
from sympy import factorint, primerange


def lift(p, active):
    h = p//5-3
    c = [Q(0)]*(p+1)
    if active:
        k = h.bit_length()
        c[2**k-1] = Q(k+1)
        c[2**(k+1)-1] = Q(-k)
    else:
        c[p] = Q(1)
        c[(p-1)//2] = Q(-1)
    poles = sorted({Q(j) for j in range(h)} | {Q(j,2) for j in range(h)})
    f = dict.fromkeys(poles,Q(0))
    for j in range(h):
        m = sum(x/(n+1+j) for n,x in enumerate(c))
        f[Q(j)] = 2*m if j==0 else m+f[Q(j,2)]/2
    b = [f[t] for t in poles]+[sum(x/(n+1)**2 for n,x in enumerate(c))*4/3,
                                Q(0 if active else -1)]
    u = list(range(h+1,h+3+len(poles)))
    assert 2*u[-1]<p
    mat = [[1/(t+i) for i in u] for t in poles]+[[Q(1,i*i) for i in u],[1]*len(u)]
    y = fmpq_mat(mat).solve(fmpq_mat([[x] for x in b]))
    for j,i in enumerate(u):
        c[2*i-1] += y[j,0]
        c[i-1] -= y[j,0]
    assert sum(c)==int(active)
    assert not any(sum(x/(n+j+1) for n,x in enumerate(c)) for j in range(h))
    assert not sum(x/(n+1)**2 for n,x in enumerate(c))
    vals = {}
    for n,x in enumerate(c):
        for l,e in factorint(n+1).items():
            vals[l]=vals.get(l,0)+x*e
    assert not any(vals.values())
    a = [x/comb(p,n) for n,x in enumerate(c)]
    w = [(-1)**j*sum(x*comb(p+1,n+j+1) for n,x in enumerate(a)) for j in range(p+1)]
    z = [Q(0)]*(p+2)
    for j in range(p-h,h,-1):
        z[j] = (w[j]-j*z[j+1])/(p+1-j)
    assert all(w[j]==(p+1-j)*z[j]+j*z[j+1] for j in range(p+1))
    A,H = Q(0),Q(0)
    for n,x in enumerate(c):
        A += x*H
        H += Q(1,n+1)
    scale = lcm(p,int(A.q),*(int(x.q) for x in z))
    assert scale%(p*p) and int(A*scale)%p==(scale//p)*int(not active)%p
    divisor = gcd(*(int(x*scale) for x in z))
    return round(log(max(abs(int(x*scale)) for x in z)//divisor)/p,3)


if __name__=='__main__':
    for p in list(primerange(31,101))+[151,211,307]:
        print(p, lift(p,False),lift(p,True))
