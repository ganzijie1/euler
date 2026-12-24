from flint import fmpq_mat as Mat,fmpq_poly as Poly,fmpq as Q
from math import factorial,comb,prod

def check(scales,N,m):
    r=len(scales)
    w=Poly([0,1])
    K=(2*r+1)*N
    d=2*N+1
    T=Poly([1])
    basis=[]
    for j in range(N+1):
        J=T*prod(m+i-w for i in range(j+1,N+1))
        basis.extend((J,(w-j)*J))
        T*=w-j
        T*=w-j-1
    M=Mat([[P[i] for P in basis] for i in range(d+1)]).inv()
    rows=[]
    for a in range(2*r+1):
        columns=[]
        S=Poly([0])
        for b in scales:
            power=2*r*N-1+a
            t=((1-w)**power)*Q(1,b**power)
            for c in scales:
                if c==b:
                    continue
                t*=Poly([(-1)**j*comb(d+j,j)*Q(c,b-c)**j*Q(b,b-c)**(d+1) for j in range(d+1)])
                t=Poly([t[j] for j in range(d+1)])
            R=Poly([0])
            binom=Poly([1])
            for j in range(d+1):
                R+=binom*t[d-j]
                binom=binom*(w-N+j)/(j+1)
            R*=Q(factorial(d),b**(N+1))
            v=M*Mat([[R[i]] for i in range(d+1)])
            A,B=[Poly([v[2*i+j,0]*b**i for i in range(N+1)]) for j in (0,1)]
            V=Poly([0]+[Q(comb(m,j)*b**j,factorial(j-1)) for j in range(1,m+1)])
            S+=A*V+B*w*V.derivative()
            columns.extend([A,B])
        assert all(S[j]==0 for j in range(N+1,K))
        rows.append([-S[N]]+[P[N] for P in columns])
    assert Mat(rows).det()!=0
count=0
for scales in [(1,2),(2,5),(1,2,3),(1,3,5,7)]:
    for N in range(1,8):
        for l in [0,1]:
            check(scales,N,2*len(scales)*N+l)
            count+=1
print(count)
