from flint import fmpq_mat as Mat, fmpq_poly as Poly, fmpq as Q
from math import lcm,comb,factorial,prod

def check(m,N):
    w=Poly([0,1])
    T=D=Poly([1])
    basis=[]
    L=lcm(*range(1,6*m+1))**12
    for j in range(N+1):
        J=T*prod((m+i-w) for i in range(j+1,N+1))
        basis.extend([J,J*(w-j)])
        T=T*(w-j)*(w-j-1)
    M=Mat([[P[i] for P in basis] for i in range(2*N+2)])
    U=prod(w-i for i in range(N+1,3*N))
    rows=[]
    V=Poly([0]+[Q(comb(m,j),factorial(j-1)) for j in range(1,m+1)])
    for r in range(3):
        R=U*w**r
        x=M.solve(Mat([[R[i]] for i in range(2*N+2)]))
        A,B=[Poly([x[2*i+j,0] for i in range(N+1)]) for j in (0,1)]
        f=A*V+B*w*V.derivative()
        C=Poly([-f[i] for i in range(N+1)])
        assert all(f[i]==0 for i in range(N+1,3*N))
        assert all((L*P[i]/factorial(N-i)).denominator==1 for i in range(N+1) for P in (A,B))
        assert all((L*C[i]).denominator==1 for i in range(N+1))
        rows.append([P[N] for P in (C,A,B)])
    assert Mat(rows).det()!=0

for m in range(3,64):
    for N in (m//3,m//2):
        check(m,N)
print('122 matrices')
