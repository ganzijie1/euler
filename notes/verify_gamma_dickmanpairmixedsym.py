from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as Mat, fmpz_mat as Z
from math import factorial as f, comb,lcm
x=P([0,1])
def test(d,N,J,weight,a=Q(577,1000)):
    mon=[(d-j-k,j,k) for j in range(d+1) for k in range(d+1-j)]
    m=len(mon)
    K=m*J-N*sum(weight[j] for i,j,k in mon)
    assert K>d
    F=P([f(i)*(-1)**i for i in range(N*d+1)])
    power=[F**i for i in range(d+1)]
    X=x*P([a]+[Q((-1)**l,l*f(l)) for l in range(1,K+1)])
    Y=P([Q((-1)**l,f(l)) for l in range(K+1)])
    forms=[X**i*Y**j*x**k for i,j,k in mon]
    cols=[(h,z) for h in range(J+1) for z in range(m)]
    eq=[[forms[z][l-h]/f(h) if l>=h else Q(0) for h,z in cols] for l in range(K)]
    for i,j,k in mon:
        for l in range(J-N*weight[j]+1,J+1):
            def coeff(h,z):
                u,v,w=mon[z]
                if w!=k or v>j or h<l:
                    return Q(0)
                return Q((-1)**(j-v)*comb(u,j-v),f(h))*power[j-v][h-l]
            eq.append([coeff(h,z) for h,z in cols])
    U,r=Mat(eq).rref()
    piv={next(j for j in range(len(cols)) if U[i,j]):i for i in range(r)}
    free=[i for i in range(len(cols)) if i not in piv]
    sol=[-sum((j+1)*U[piv[h],v] for j,v in enumerate(free)) if h in piv else Q(free.index(h)+1) for h in range(len(cols))]
    scale=f(J)*lcm(*range(1,d*N+1))**(d+1)*lcm(*(int(c.q) for c in sol))
    row=[P([scale*sol[h*m+z]/f(h) for h in range(J+1)]) for z in range(m)]
    T=sum((-1)**i*f(i) for i in range(N))
    rows=[]
    for h in range(m*m+1):
        real=sum(b*forms[z] for z,b in enumerate(row))
        assert all(real[l]==0 for l in range(K))
        vals=[int(b(1)) for b in row]
        for i,j,k in mon:
            v=sum(t*comb(u,j-y)*(-T)**(j-y) for t,(u,y,w) in zip(vals,mon) if w==k and y<=j)
            assert v%f(N)**weight[j]==0
        rows.append(vals)
        if Z(rows).rank()==m:
            return h+1-m
        new=[]
        for i,j,k in mon:
            b=row[mon.index((i,j,k))]
            v=x*b.derivative()+(i+k-j*x)*b
            if j:
                v+=x*(i+1)*row[mon.index((i+1,j-1,k))]
            if k:
                v-=(i+1)*row[mon.index((i+1,j,k-1))]
            new.append(v)
        row=new
    raise AssertionError((d,N,J,weight))
if __name__=='__main__':
    out=[]
    for d in (1,2,3):
        for N in (2,3,4):
            for w in ([0]+[1]*d,list(range(d+1))):
                J=N*sum(w)//(d+1)+2
                out.append(test(d,N,J,w))
    print(len(out),max(out))
