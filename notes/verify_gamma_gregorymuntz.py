from flint import fmpq_mat,fmpq
from sympy import factorint,isprime
from collections import defaultdict
from math import prod
def check(N,m,D,side):
    b=fmpq(100*D,N)
    w=1
    while 8*w<N:w*=2
    def project(cols):
        B=defaultdict(int)
        for a,c in cols.items():
            B[a]+=c
            B[w]-=c
            dz=w.bit_length()-1
            for q,v in factorint(a).items():
                i=0
                while (q<<i)*8<N:i+=1
                B[q<<i]-=v*c
                B[w]+=v*c
                dz+=v*(i-(w.bit_length()-1))
            B[2*w]+=dz*c
            B[w]-=dz*c
        assert sum(B.values())==0
        vals=defaultdict(int)
        for a,c in B.items():
            for q,v in factorint(a).items():vals[q]+=v*c
        assert not any(vals.values())
        assert all(B[a]==c for a,c in cols.items())
    def index(j):return j+1 if not side else N-1-j
    I=[j for j in range(m,D+1) if not side or not isprime(index(j))]
    F={}
    for j in reversed(I):
        L=[l for l in I if l>j]
        f={j:fmpq(1)}
        if L:
            H=fmpq_mat([[fmpq(1,l+k+1) for l in L] for k in L])
            v=H.solve(fmpq_mat([[fmpq(-1,j+k+1)] for k in L]))
            f.update({l:v[i,0]*b**(j-l) for i,l in enumerate(L)})
        assert sum(c*b**(l+j)/(l+j+1) for l,c in f.items())==b**(2*j)*prod(fmpq(l-j,l+j+1)**2 for l in L)/(2*j+1)
        F[j]=f.copy()
        for l in L:
            if 2*l>D:continue
            u=round(f[l])-f[l]
            for i,c in F[l].items():f[i]+=u*c
        project({index(l):int(round(c))*(-1)**l for l,c in f.items()})
    return len(I)
if __name__=='__main__':
    print(sum(check(N,4,28,s) for s in (0,1) for N in (5003,8192,9999)))
