from flint import nmod_mat
from verify_gamma_gregory_pencil import coefficients


def compute(p,a,prec):
    n=p**a
    u=p-1
    mod=p**(prec+a)
    def invert(x):
        v=0
        while x%p==0:
            x//=p
            v+=1
        return v,pow(x,-1,mod)
    inv=[None]+[invert(i) for i in range(1,2*n+1)]
    weights=[p**(i//u-inv[i+1][0])*inv[i+1][1]%mod for i in range(2*n)]
    h=[1]
    for i in range(1,2*n):
        h.append(-sum(weights[j]*h[i-j]*(p if j%u>i%u else 1)
                      for j in range(1,i+1))%mod)
    z=[0]+[-h[i]*inv[i][1]*p**(a-inv[i][0])%mod for i in range(1,2*n)]
    assert all(z[i]%p==0 for i in range(1,2*n) if i!=n)
    def entry(i,j):
        k=i+j+1
        l=(i+u-1)//u+j//u-k//u
        return z[k]//p if l==-1 else z[k]*p**l%mod
    # A factor 1/p in some entries costs one digit. Recompute with a guard.
    mod//=p
    mat=nmod_mat([[entry(i,j)%mod for j in range(n)] for i in range(n)],mod)
    rows=[]
    cols=[]
    s=0
    for i in range(n):
        s=(s*(p if i and i%u==0 else 1)+z[i])%mod
        cols.append([(-s)%mod,pow(p,i//u,mod)])
        rows.append([(t*(1 if i%u==0 else p))%mod for t in cols[-1]])
    b=nmod_mat(rows,mod)
    c=nmod_mat(cols,mod)
    scale=pow(z[n],-1,mod)
    sol=b-b
    for _ in range(2*(a+prec)+2):
        v=b-mat*sol
        if v==b-b:
            break
        sol+=nmod_mat(list(reversed(v.tolist())),mod)*scale
    assert mat*sol==b
    if a>=2:
        for i in range(n):
            for j in (0,1):
                value=int(sol[i,j])*p**(i//u)
                assert value%n==0
                expected=(-int(i==0)+int(i<p) if j==0 else
                          -int(1<=i<p)-int(i==1)*pow(2,-1,p))
                assert (value//n-expected)%p==0,(p,n,i,j,value//n)
    t=c.transpose()*sol
    nums=[n-int(t[0,0]),-int(t[0,1])-int(t[1,0]),-int(t[1,1])]
    assert all(x%n==0 for x in nums)
    return [x//n%(mod//n) for x in nums]


if __name__=='__main__':
    for p,k in [(5,4),(7,3)]:
        for a in range(1,k+1):
            v=compute(p,a,7)
            if a<=2:
                assert v==[int(x.p)*pow(int(x.q),-1,p**6)%p**6 for x in coefficients(p**a)]
            print(p,a,v,flush=True)
