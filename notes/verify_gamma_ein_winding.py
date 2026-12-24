"""Exact checks for the two winding calculations."""
import sympy as sp


def quadratic(d):
    t,x = sp.symbols('t x')
    z = sp.symbols('z:'+str(d))
    for p in (2,3,5):
        f = [1]+[j*x**(p**j) for j in range(1,d+1)]
        pairs = [(i,j) for i in range(d+1) for j in range(i,d+1)]
        exps = [sp.degree(f[i]*f[j],x) for i,j in pairs]
        assert len(exps)-len(set(exps)) == (d-1 if p==2 else 0)
        if p==2:
            b = [v-t*a for v,a in zip(z,f[1:])]
            for j in range(1,d):
                h = (j+1)*b[j-1]**2+j*j*t*b[j]
                assert sp.degree(sp.expand(h),t) == 1


def jet(d,m):
    w,t = sp.symbols('w t')
    for j in range(1,d+1):
        for r in range(1,m+1):
            for h in range(1,d+1):
                first = min([l for l in range(1,m+1)
                             if h*r<j*l or (h*r==j*l and l>=r)]+[m+1])
                if first>r:
                    continue
                assert h*r<=j*first
                if h*r==j*first:
                    assert (j,r)==(h,first)
            a = sp.Integer(3)
            c = sum(w**u/sp.factorial(u) for u in range(j+1))
            delta = (sum((a*t)**l/sp.factorial(l) for l in range(r+1))
                     *sum((-1)**(l+1)*(a*t)**l/sp.factorial(l)
                          for l in range(r,r+1)))
            assert sp.expand(c*delta).coeff(w,j).coeff(t,r)==(
                (-1)**(r+1)*a**r/(sp.factorial(j)*sp.factorial(r)))


if __name__=='__main__':
    for d in range(1,9):
        quadratic(d)
    jet(8,8)
    print('Quadratic multiplicities and winding jets checked through order 8.')
