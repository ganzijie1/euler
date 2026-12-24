from math import factorial as f, lcm, comb
from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as M, fmpz_mat as Z
x=P([0,1])
def test(a,N,J,slack):
    B=J-N
    K=5*J-2*N-slack
    H=[Q(0)]
    for j in range(1,N+J+2):
        H.append(H[-1]+Q(1,j))
    def T(i,h,n):
        return f(n)*(H[n] if h else 1)*(-1)**(n*(1-i))
    basis=[]
    for h in range(2):
        for j in range(J+1):
            row=[P([]) for _ in range(5)]
            row[h]=x**j/f(j)
            for i in range(2):
                row[i+2]=-P([T(i,h,j-l) for l in range(j+1)])/f(j)
            basis.append(row)
    for i in range(2,5):
        for j in range(1+(J if i==4 else B)):
            row=[P([]) for _ in range(5)]
            row[i]=x**j/f(j)
            basis.append(row)
    def series(i):
        return P([Q(T(i,0,n),f(n)**2) for n in range(K+1)])
    e,c=map(series,range(2))
    A,C=[P([-6*a**h/h]+[Q(-5*T(0,0,n)-T(1,0,n),n**h*f(n)**2) for n in range(1,K+1)]) for h in (1,2)]
    def L(r):
        u,v,p,y,w=r
        return x*(w+u*A+v*C)+5*p*e-c*y
    forms=list(map(L,basis))
    eq=[[Q(T(i,h,j+l),f(j)) for h in range(2) for j in range(J+1)]+[0]*(J+1) for i in range(2) for l in range(1,-B)]
    U,r=M(eq+[[v[i] for v in forms] for i in range(K)]).rref()
    piv={next(j for j in range(len(forms)) if U[i,j]):i for i in range(r)}
    free=next(j for j in range(len(forms)) if j not in piv)
    sol=[-U[piv[j],free] if j in piv else Q(int(j==free)) for j in range(len(forms))]
    m=f(J)*lcm(*range(1,N+J+1))*comb(N,min(N,J))*lcm(*(int(t.q) for t in sol))*int(a.q)
    row=[sum(m*t*b[i] for t,b in zip(sol,basis)) for i in range(5)]
    F=[[sum(T(i,h,n) for n in range(N)) for h in range(2)] for i in range(2)]
    rows=[]
    for j in range(40):
        R=L(row)
        assert all(R[i]==0 for i in range(K)) and row[1]
        assert all(z.q==1 for p in row for z in p.coeffs())
        t=[int(v(1)) for v in row]
        assert all(int(t[i+2]+t[0]*g+t[1]*h)%f(N)==0 for i,(g,h) in enumerate(F))
        rows.append(t)
        if Z(rows).rank()==5:
            return j-4
        u,v,p,y,w=row
        row=[x*u.derivative()+u+v,x*v.derivative()+v,x*(p.derivative()-p-u),
             x*(y.derivative()+y+u),x*w.derivative()+w+6*u+6*a*v]
    raise AssertionError
if __name__=='__main__':
    out=[test(Q(577,1000),N,N+gap,l) for N in (12,15,18) for gap in (-3,-1,0,2) for l in (0,1)]
    print(len(out),max(out))
