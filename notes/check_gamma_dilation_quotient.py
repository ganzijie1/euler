"""The two-dimensional quadratic form on integral (S,A) with rational weights."""
from math import comb, lcm
from flint import fmpq as Q, fmpq_mat as Mat
from sympy import primerange


def quotient(r,N,M):
    n=M-N+1
    mom=[Q(1)]
    for j in range(2*n):
        mom.append(mom[-1]*(N+j)/(N+r+j))
    gram=Mat([[mom[i+j] for j in range(n)] for i in range(n)])
    D=lcm(*range(1,r+1))
    p=[sum((-1)**(i-1)*comb(r,i)*(D//i) for i in range(j+1,r+1)) for j in range(r)]
    rows=[]
    for q in primerange(2,M+r):
        vals=[0]*(M+r)
        power=int(q)
        while power<M+r:
            for k in range(power,M+r,power):
                vals[k]+=1
            power*=int(q)
        rows.append([sum(a*b for a,b in zip(p,vals[k:k+r])) for k in range(N,M+1)])
    reduced,rank=Mat(rows).rref()
    H=[Q(0)]
    for j in range(1,M):
        H.append(H[-1]+Q(1,j))
    constraints=Mat([[1]*n,H[N-1:]]+reduced.tolist()[:rank])
    rhs=Mat([[1,0],[0,1]]+[[0,0]]*rank)
    dual=gram.solve(constraints.transpose())
    lifts=dual*(constraints*dual).solve(rhs)
    assert constraints*lifts==rhs
    metric=lifts.transpose()*gram*lifts
    a,b,c=metric[0,0],metric[0,1],metric[1,1]
    u,v=(1,0),(0,1)
    while True:
        if c<a:
            a,c=c,a
            u,v=v,u
        k=int((b/a+Q(1,2)).floor())
        if k==0:
            break
        c,b=c-2*k*b+k*k*a,b-k*a
        v=tuple(i-k*j for i,j in zip(v,u))
    assert abs(u[0]*v[1]-u[1]*v[0])==1
    beta=Q(1,r*comb(N+r-1,r))
    factor=beta**2*Q(N+r-1,N-1)**2/(r+1)**2
    factor+=beta**2*Q(r*(N+r-1),(N-1)**2*(N-2))/(r+1)**2
    return u,v,a*factor,c*factor,lifts


if __name__=="__main__":
    for r in (4,8,12,16,20,28,40,64):
        u,v,m1,m2,_=quotient(r,24,96)
        print(r,u,v,float(m1)**.5,float(m2)**.5,flush=True)

