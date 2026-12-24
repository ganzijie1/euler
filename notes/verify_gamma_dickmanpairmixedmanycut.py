from math import factorial as f, prod, comb, gcd,lcm
from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as Mat, fmpz_mat as Z
x=P([0,1])
def test(b,c,a,N,J,slack):
    r=len(b)
    B=J-N
    s=len(c)
    k=s*J+r*(B+1)-slack
    basis=[]
    for u in c:
        for j in range(J+1):
            basis.append([w*x**j/f(j) for w in u]+[P([w*Q(f(j-l),f(j)*v**(j-l))*(-1)**(j-l) for l in range(j+1)]) for v,w in zip(b,u)]+[P([])])
    eq=[[u[i]*Q((-1)**j*comb(j+h,j),v**j) for u in c for j in range(J+1)] for h in range(1,-B) for i,v in enumerate(b)]
    exp=[P([Q((-v)**i,f(i)) for i in range(k+1)]) for v in b]
    ein=[P([-a]+[-Q((-v)**i,i*f(i)) for i in range(1,k+1)]) for v in b]
    def L(row):
        return x*(row[-1]-sum(g*q for g,q in zip(ein,row)))+sum(Q(1,v)*p*e for v,p,e in zip(b,row[r:],exp))
    forms=list(map(L,basis))
    A=Mat([row+[0]*(len(basis)-s*(J+1)) for row in eq]+[[v[i] for v in forms] for i in range(k)])
    U,h=A.rref()
    piv={next(j for j in range(len(basis)) if U[i,j]):i for i in range(h)}
    free=next(j for j in range(len(basis)) if j not in piv)
    sol=[-U[piv[j],free] if j in piv else Q(int(j==free)) for j in range(len(basis))]
    size=f(J)*prod(b)**J*lcm(*(int(v.q) for v in sol))*comb(N,min(N,J))
    row=[sum(size*c*y[i] for c,y in zip(sol,basis)) for i in range(2*r+1)]
    D=f(N)
    while gcd(D,prod(b))!=1:
        D//=gcd(D,prod(b))
    F=[sum(f(i)*pow(-v,-i,D) for i in range(N))%D for v in b]
    rows=[]
    for t in range(slack+(r+2)**2+2):
        form=L(row)
        assert all(form[i]==0 for i in range(k)) and row[0]
        assert all(z.q==1 for p in row for z in p.coeffs())
        vals=[int(v(1)) for v in row]
        assert all((v-w*s)%D==0 for w,v,s in zip(vals,vals[r:],F))
        rows.append(vals)
        if Z(rows).rank()==r+s:
            return t-r-s+1
        row=[x*q.derivative()+q for q in row[:r]]+[x*(p.derivative()-v*(p-q)) for p,v,q in zip(row[r:],b,row)]+[x*row[-1].derivative()+row[-1]-sum(row[:r])]
    raise AssertionError
if __name__=='__main__':
    out=[]
    for r in (3,4,5,6):
        c=[[int(j==i)-2*int(j==i+1)+int(j==i+2) for j in range(r)] for i in range(r-2)]
        for n in (1,2,3):
            for slack in (0,1):
                J=(r*n+4)//(r-2)+6
                out.append(test([2**i for i in range(r)],c,Q(0),J+n+1,J,slack))
    print(len(out),max(out))




