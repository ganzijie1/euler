from math import prod,factorial as f,lcm,gcd
from itertools import product
from flint import fmpq as Q,fmpq_poly as P,fmpq_mat as Mat,fmpz_mat as Z
x=P([0,1])
def test(b,mon,N):
    m=len(mon)
    J=N//m+1
    jet=[sum(w==v for w in b[:i]) for i,v in enumerate(b)]
    fact=[P([1])]
    for j in range(1,N+1):
        fact.append(fact[-1]*(x+j))
    F=[P([Q((-1)**j*int(fact[j][h]),v**j) for j in range(N+1)]) for h,v in zip(jet,b)]
    G=[prod(t**v for t,v in zip(F,tr)) for tr in mon]
    eq=Mat([[p[h-l]/f(h) if h>=l else 0 for h in range(J+1) for p in G] for l in range(J-N+1,J+1)])
    U,rank=eq.rref()
    cols=m*(J+1)
    piv={next(j for j in range(cols) if U[i,j]):i for i in range(rank)}
    free=[j for j in range(cols) if j not in piv]
    sol=[-sum((i+1)*U[piv[j],h] for i,h in enumerate(free)) if j in piv else Q(free.index(j)+1) for j in range(cols)]
    L=f(J)*prod(b)**J*lcm(*range(1,N+1))**(1+(1+max(jet))*max(map(sum,mon)))*lcm(*(int(c.q) for c in sol))
    row=[P([L*sol[m*h+i]/f(h) for h in range(J+1)]) for i in range(m)]
    D=f(N)
    while gcd(D,prod(b))!=1:
        D//=gcd(D,prod(b))
    T=[sum(int(fact[j][h])*pow(-v,-j,D) for j in range(N))%D for h,v in zip(jet,b)]
    weights=[prod(t**j for t,j in zip(T,tr)) for tr in mon]
    rows=[]
    for k in range(m*J-N+m*m+m+1):
        assert all(c.q==1 for p in row for c in p.coeffs())
        vals=[int(p(1)) for p in row]
        assert sum(v*w for v,w in zip(vals,weights))%D==0
        rows.append(vals)
        if Z(rows).rank()==m:
            return k+1-m
        new=[x*p.derivative()+(sum(tr)+x*sum(i*v for i,v in zip(tr,b)))*p for p,tr in zip(row,mon)]
        for p,tr in zip(row,mon):
            for h,j in enumerate(tr):
                if j:
                    q=list(tr)
                    q[h]-=1
                    if jet[h]:
                        q[h-1]+=1
                        new[mon.index(tuple(q))]+=j*p
                    else:
                        new[mon.index(tuple(q))]-=b[h]*j*x*p
        row=new
    raise AssertionError
if __name__=='__main__':
    results=[]
    for b in [(1,1),(1,1,1),(1,1,2),(-1,-1,1,1)]:
        for d in (1,2):
            mon=[t for t in product(range(d+1),repeat=len(b)) if sum(t)<=d]
            for N in [2*len(mon)+1,3*len(mon)]:
                results.append(test(b,mon,N))
    print(len(results),max(results))


