from math import comb, factorial as f
from flint import fmpq as Q, fmpq_poly as Poly, fmpq_mat as Mat, fmpz_mat as ZZ
x=Poly([0,1])
scales=[1,2,4]
c=[1,-2,1]
def check(n,k,gap):
    J=3*n+k+gap
    def p(b,j):
        return Poly([Q(f(j-i),(-b)**(j-i)*f(j)) for i in range(j+1)])
    exps=[Poly([Q((-b)**l,f(l)) for l in range(k+1)]) for b in scales]
    analytic=Poly([0,0]+[Q(-sum(ci*(-b)**l for ci,b in zip(c,scales)),l*f(l)) for l in range(1,k+1)])
    def linear(row):
        return sum(Q(ci,b)*e*t for ci,b,e,t in zip(c,scales,exps,row[1:]))-row[0]*analytic
    basis=[[x**j/f(j)]+[p(b,j) for b in scales] for j in range(J+1)]
    L=list(map(linear,basis))
    eq=[[Q(comb(j+l,j),(-b)**j) for j in range(J+1)] for b in scales for l in range(1,n+1)]
    eq.extend([[v[h] for v in L] for h in range(k)])
    U=Mat(eq).rref()[0]
    W=Mat(eq).rank()
    free=[]
    cols={}
    for i in range(W):
        col=next(j for j in range(J+1) if U[i,j])
        cols[col]=i
    j=next(j for j in range(J+1) if j not in cols)
    sol=[-U[cols[h],j] if h in cols else Q(int(h==j)) for h in range(J+1)]
    from math import lcm
    scale=lcm(*(int(v.q) for v in sol))*4**J*f(J)
    row=[sum(sol[j]*scale*t[jj] for j,t in enumerate(basis)) for jj in range(4)]
    modulus=f(J)*f(n)
    modulus//=modulus&-modulus
    vals=[]
    for b in scales:
        inv=pow(-b,-1,modulus)
        vals.append(sum(f(l)*pow(inv,l,modulus) for l in range(J+n+1))%modulus)
    rows=[]
    for step in range(gap+10):
        assert all(linear(row)[h]==0 for h in range(k))
        assert all(v.q==1 for t in row for v in t.coeffs())
        v=[int(t(1)) for t in row]
        assert all((v[i+1]-v[0]*vals[i])%modulus==0 for i in range(3))
        rows.append(v)
        if ZZ(rows).rank()==4:
            return step
        q=row[0]
        row=[x*q.derivative()+q]+[x*(t.derivative()-b*(t-q)) for b,t in zip(scales,row[1:])]
    raise AssertionError((n,k,gap))
if __name__=='__main__':
    tests=[check(n,k,gap) for n in range(1,10) for k in [0,1,n,2*n] for gap in [0,2]]
    print(len(tests),max(tests))
