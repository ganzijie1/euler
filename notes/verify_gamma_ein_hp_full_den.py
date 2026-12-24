"""Finite-field tests for the auxiliary pair and integer prime-power intersections."""
from math import factorial, gcd, comb
from flint import nmod_mat


def check(n,m,r,D):
    mod=1000000007
    H=[0]
    for j in range(1,n+1):
        H.append((H[-1]+pow(j,-1,mod))%mod)
    Q=[comb(n,j)**2*factorial(j)%mod for j in range(n+1)]
    P=[w*(2*H[n-j]-H[j])%mod for j,w in enumerate(Q)]
    basis=[(a,i,j) for a in range(2) for i in range(r+2-a) for j in range(D-i+1)]
    target=[(i,j) for i in range(r+2) for j in range(D-i+2)]
    k,h=len(basis),len(target)
    L=(k*(m+1)-1)//(h-1)
    mat=nmod_mat(h*L,k*(m+1),mod)
    def output(a,i,j,l):
        if a:
            yield i+1,j,l,1
        for b,w in enumerate(Q):
            y=P[b] if a else w
            yield i,j,b+l,y
            yield i,j+1,b+l+0,b*y+a*w
    for b,(a,i,j) in enumerate(basis):
        for l in range(m+1):
            for u,v,y,c in output(a,i,j,l):
                if y<L:
                    mat[h*y+target.index((u,v)),k*l+b]=c%mod
    assert nmod_mat([[int(mat[i,j]) for j in range(k)] for i in range(h)],mod).rank()==h-1
    sol,dim=mat.nullspace()
    assert dim>0
    row={(a,i,j,l):sum((u+1)*int(sol[k*l+b,u]) for u in range(dim))%mod
         for l in range(m+1) for b,(a,i,j) in enumerate(basis)}
    rows=[]
    for step in range(2*k):
        nxt={}
        vals={b:0 for b in basis}
        coeff={}
        def add(a,i,j,l,c):
            if c:
                idx=a,i,j,l
                nxt[idx]=(nxt.get(idx,0)+c)%mod
        for (a,i,j,l),c in row.items():
            if not c:
                continue
            vals[a,i,j]=(vals[a,i,j]+c)%mod
            if l<L:
                for u,v,y,w in output(a,i,j,l):
                    if y<L:
                        key=u,v,y
                        coeff[key]=(coeff.get(key,0)+c*w)%mod
            add(a,i,j,l+1,(l-2*n*j)*c)
            add(a,i,j,l,-j*c)
            add(a,i,j+1,l+1,n*n*(D-i-j)*c)
            add(a,i,j-1,l+1,-j*c)
            add(a,i-1,j+1,l,i*c)
            if a:
                add(0,i,j,l+1,-c)
        assert not any(coeff.values())
        rows.append(list(vals.values()))
        if len(rows)>=k and nmod_mat(rows,mod).rank()==k:
            print(n,m,r,D,L,dim,k,step)
            return
        row=nxt
    raise AssertionError('rank')


for r in (1,2):
    for m in (4,7):
        check(m+3,m,r,2*r+5)

q=[1,2]
for n in range(1,513):
    q.append(2*(n+1)*q[n]-n*n*q[n-1])
count=0
for N in [8,16,32,64,128,256]:
    vals=[gcd(a,factorial(4*N)) for a in q[N:2*N+1]]
    for i,a in enumerate(vals):
        n=N+i
        prev,cur=0,1
        for j in range(i+1,N+1):
            assert cur%gcd(a,vals[j])==0 and 0<cur<=(4*N)**(j-i)
            prev,cur=cur,2*(N+j+1)*cur-(N+j)**2*prev
            count+=1
print(count,'pair checks')
