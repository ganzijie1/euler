from flint import fmpq as Q,fmpq_poly as P,fmpq_mat as Mat,fmpz_mat as ZZ
from math import factorial as f,lcm,comb
x=P([0,1])
def check(m,a,n,J,k):
    wide=n<=0
    rank=2*m-int(wide)
    exp=P([Q((-1)**i,f(i)) for i in range(k+1)])
    ein=P([-a]+[Q((-1)**(i+1),f(i)*i) for i in range(1,k+1)])
    def L(row):
        return [x*row[2*i+2]+exp*row[2*i+1]-x*ein*row[2*i] for i in range(m-1)]
    def diff(row):
        res=[]
        for i in range(m):
            q,p=row[2*i:2*i+2]
            res.extend([x*q.derivative()+q-i*row[2*i-2],x*p.derivative()-x*(p-q)-i*row[2*i-1]])
        return res
    pairs=[[x**j/f(j),P([Q((-1)**(j-i)*f(j-i),f(j)) for i in range(j+1)])] for j in range(J+1)]
    base=[[P([])]*(2*i)+pair+[P([])]*(2*m-2-2*i) for i in range(m) for pair in pairs]
    eq=[[0]*(i*(J+1))+[(-1)**j*comb(j+l,j) for j in range(J+1)]+[0]*((m-1-i)*(J+1)) for i in range(m) for l in range(1,n+1)]
    if wide:
        for b in base:
            b[-1]=P([])
        base.extend([P([])]*(2*i+1)+[x**r/f(r)]+[P([])]*(2*m-2*i-2) for i in range(m-1) for r in range(1-n))
    forms=list(map(L,base))
    eq.extend([[t[c][i] for t in forms] for i in range(k) for c in range(m-1)])
    U,h=Mat(eq).rref()
    piv={next(j for j in range(len(base)) if U[i,j]):i for i in range(h)}
    free=next(j for j in range(len(base)) if j not in piv)
    sol=[-U[piv[j],free] if j in piv else Q(int(j==free)) for j in range(len(base))]
    size=f(J)*lcm(*(int(c.q) for c in sol))
    row=[sum(size*c*b[r] for c,b in zip(sol,base)) for r in range(2*m)]
    T=sum((-1)**i*f(i) for i in range(n+J))
    vals=[]
    assert row[0]
    for j in range(m*(J-n)-(m-1)*k+2*m*m+1):
        form=L(row)
        assert all(not t[i] for t in form for i in range(k))
        assert all(c.q==1 for b in row for c in b.coeffs())
        val=[int(b(1)) for b in row[:rank]]
        vals.append(val)
        modulus=f(J)*f(n) if n>0 else f(J+n)
        assert all((val[i+1]-T*val[i])%modulus==0 for i in range(0,rank-1,2))
        if ZZ(vals).rank()==rank:
            return j
        row=diff(row)
    raise AssertionError
if __name__=='__main__':
    from sys import argv
    for m in range(2,9):
        if '--wide' in argv:
            out=[check(m,a,n,(m-1)*d,m*d-n) for a in (Q(0),Q(577,1000)) for n in (0,-1,-2) for d in (3,4)]
            print(m,len(out),min(out),max(out),flush=True)
            continue
        out=[check(m,a,n,n+(m-1)*d,m*d) for a in (Q(0),Q(577,1000)) for n in (1,3,5) for d in (2,3)]
        print(m,len(out),min(out),max(out),flush=True)
