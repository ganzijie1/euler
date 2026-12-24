from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as Mat, fmpz_mat as ZZ
from math import factorial as f, lcm, comb
x=P([0,1])
def check(a,n,J,k):
    exp=P([Q((-1)**i,f(i)) for i in range(k+1)])
    ein=P([-a]+[Q((-1)**(i+1),f(i)*i) for i in range(1,k+1)])
    def L(row):
        q,p,t,r=row
        return x*t+exp*p-x*ein*q
    pairs=[]
    for d in range(J-n+1):
        q=P([Q(0)]*d+[Q(comb(n,l),f(d+l+1)) for l in range(n+1)])
        p=P([sum(q[i]*(-1)**(i-r)*f(i-r) for i in range(r,J+1)) for r in range(J+1)])
        pairs.append([q,p])
    base=[b+[P([]),P([])] for b in pairs]+[[P([]),P([])]+b for b in pairs]
    eq=[]
    forms=list(map(L,base))
    eq.extend([[t[i] for t in forms] for i in range(k)])
    A=Mat(eq)
    U,h=A.rref()
    piv={next(j for j in range(len(base)) if U[i,j]):i for i in range(h)}
    free=next(j for j in range(len(base)) if j not in piv)
    sol=[-U[piv[j],free] if j in piv else Q(int(j==free)) for j in range(len(base))]
    size=lcm(*range(1,J+2))*f(J)*lcm(*(int(c.q) for c in sol))
    row=[sum(size*c*b[r] for c,b in zip(sol,base)) for r in range(4)]
    T=sum((-1)**i*f(i) for i in range(n+J))
    vals=[]
    assert row[0]
    for j in range(2*J-2*n-k+8):
        form=L(row)
        assert all(not form[i] for i in range(k))
        assert all(c.q==1 for b in row for c in b.coeffs())
        u,v,w,s=[int(b(1)) for b in row]
        vals.append([u,v,w,s])
        assert (s-T*w)%(f(J)*f(n))==0
        assert (v-T*u)%(f(J)*f(n))==0
        if ZZ(vals).rank()==4:
            return j
        q,p,t,r=row
        row=[x*q.derivative()+q,x*p.derivative()-x*(p-q),x*t.derivative()+t-q,x*r.derivative()-x*(r-t)-p]
    raise AssertionError
if __name__=='__main__':
    out=[check(a,n,J,2*J-2*n-gap) for a in (Q(0),Q(1),Q(577,1000)) for n in range(1,9) for J in (2*n+6,3*n+6) for gap in (0,1,3)]
    out.extend(check(a,n,n+d,2*d-gap) for a in (Q(0),Q(1),Q(577,1000)) for n in range(3,20) for d in (2,3,4) for gap in (0,1))
    assert len(out)==450 and set(out)=={3}
    print(len(out),max(out))


