from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as Mat, fmpz_mat as ZZ
from math import factorial as f, lcm, comb
x=P([0,1])
def check(a,n,J,k):
    exp=P([Q((-1)**i,f(i)) for i in range(k+1)])
    ein=P([-a]+[Q((-1)**(i+1),f(i)*i) for i in range(1,k+1)])
    def L(row):
        q,p,t,r,z=row
        return x*t+exp*p-x*ein*q,x*z+exp*r-x*ein*t
    base=[[x**j/f(j),P([Q((-1)**(j-i)*f(j-i),f(j)) for i in range(j+1)]),P([])] for j in range(J+1)]
    base=[b[:2]+[P([]),P([])] for b in base]+[[P([]),P([])]+b[:2] for b in base]
    eq=[[(-1)**j*comb(j+i,j) for j in range(J+1)]+[0]*(J+1) for i in range(1,n+1)]
    eq.extend([r[J+1:]+r[:J+1] for r in eq[:]])
    base=[b+[P([])] for b in base]+[[P([])]*4+[x**j/f(j)] for j in range(J+1)]
    eq=[r+[0]*(J+1) for r in eq]
    forms=list(map(L,base))
    eq.extend([[t[c][i] for t in forms] for i in range(k) for c in range(2)])
    A=Mat(eq)
    U,h=A.rref()
    piv={next(j for j in range(len(base)) if U[i,j]):i for i in range(h)}
    free=next(j for j in range(len(base)) if j not in piv)
    sol=[-U[piv[j],free] if j in piv else Q(int(j==free)) for j in range(len(base))]
    size=f(J)*lcm(*(int(c.q) for c in sol))
    row=[sum(size*c*b[r] for c,b in zip(sol,base)) for r in range(5)]
    T=sum((-1)**i*f(i) for i in range(n+J))
    vals=[]
    assert row[0]
    for j in range(3*J-2*n-2*k+11):
        form=L(row)
        assert all(not t[i] for t in form for i in range(k)),(a,n,J,k,j,[(l,i,t[i]) for l,t in enumerate(form) for i in range(k) if t[i]][:4])
        assert all(c.q==1 for b in row for c in b.coeffs())
        u,v,w,s,z0=[int(b(1)) for b in row]
        vals.append([u,v,w,s,z0])
        assert (s-T*w)%(f(J)*f(n))==0
        assert (v-T*u)%(f(J)*f(n))==0
        if ZZ(vals).rank()==5:
            return j
        q,p,t,r,z=row
        row=[x*q.derivative()+q,x*p.derivative()-x*(p-q),x*t.derivative()+t-q,x*r.derivative()-x*(r-t)-p,x*z.derivative()+z-2*t]
    raise AssertionError
if __name__=='__main__':
    out=[check(a,n,J,(3*J-2*n)//2-gap) for a in (Q(0),Q(1),Q(577,1000)) for n in range(1,9) for J in (2*n+6,3*n+6) for gap in (0,1,2)]
    print(len(out),min(out),max(out))
