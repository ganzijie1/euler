import sympy as s
from flint import arb,ctx


def pencil():
    t,x,y=s.symbols('t x y')
    c=[(i*i+2)*t+i+1 for i in range(1,7)]+[y]
    def v(n):
        return s.Matrix([[s.multiplicity(p,n) for p in [2,3,5,7,11,13]]])
    rows=[]
    for n in range(2,9):
        w=v(n)
        for k in range(1,n):
            for j in range(-k,k+1):
                w-=(-1)**abs(j)*s.binomial(2*k,k+j)*c[k-1]*v(n+j)
        rows.append([s.harmonic(n)-s.Rational(1,2*n)-x]+list(w))
    d=s.Matrix(rows).det(method='domain-ge').expand()
    a,b=d.coeff(y),d.subs(y,0)
    r=s.resultant(a,b,t)
    for f in [a,b]:
        print(s.degree(f,t),f.coeff(t,s.degree(f,t)))
    print(s.factor(r))
    ctx.prec=256
    for f in [a.coeff(t,5),b.coeff(t,6),r]:
        p=s.Poly(f,x).clear_denoms()[1]
        z=arb(0)
        for coeff in p.all_coeffs():
            z=z*arb.const_euler()+int(coeff)
        assert not z.contains(0)


if __name__=='__main__':
    pencil()
