from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as Mat, fmpz_mat as ZZ
from math import factorial as f, lcm, comb
x=P([0,1])
def check(a,n,J,k):
    exp=P([Q((-1)**i,f(i)) for i in range(k+1)])
    ein=P([-a]+[Q((-1)**(i+1),f(i)*i) for i in range(1,k+1)])
    def L(row):
        q,p,t=row
        return x*t+exp*p-x*ein*q
    base=[[x**j/f(j),P([Q((-1)**(j-i)*f(j-i),f(j)) for i in range(j+1)]),P([])] for j in range(J+1)]
    base.extend([[P([]),P([]),x**j/f(j)] for j in range(J+1)])
    eq=[[(-1)**j*comb(j+i,j) for j in range(J+1)]+[0]*(J+1) for i in range(1,n+1)]
    forms=list(map(L,base))
    eq.extend([[t[i] for t in forms] for i in range(k)])
    A=Mat(eq)
    U,h=A.rref()
    piv={next(j for j in range(len(base)) if U[i,j]):i for i in range(h)}
    free=next(j for j in range(len(base)) if j not in piv)
    sol=[-U[piv[j],free] if j in piv else Q(int(j==free)) for j in range(len(base))]
    size=f(J)*lcm(*(int(c.q) for c in sol))
    row=[sum(size*c*b[r] for c,b in zip(sol,base)) for r in range(3)]
    T=sum((-1)**i*f(i) for i in range(n+J))
    vals=[]
    assert row[0]
    for j in range(2*J-n-k+4):
        form=L(row)
        assert all(not form[i] for i in range(k))
        assert all(c.q==1 for b in row for c in b.coeffs())
        u,v,w=[int(b(1)) for b in row]
        vals.append([u,v,w])
        assert (v-T*u)%(f(J)*f(n))==0
        if ZZ(vals).rank()==3:
            return j
        q,p,t=row
        row=[x*q.derivative()+q,x*p.derivative()-x*(p-q),x*t.derivative()+t-q]
    raise AssertionError
if __name__=='__main__':
    out=[check(a,n,J,2*J-n-gap) for a in (Q(0),Q(1),Q(577,1000)) for n in range(1,9) for J in (n+5,2*n+5) for gap in (0,1,3)]
    print(len(out),max(out))
