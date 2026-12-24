from math import factorial,comb
from flint import fmpz_mat,fmpz_poly


def check(N,k,s):
    a=N-k-2
    L=N+k-s
    q=[factorial(i)*comb(N,i)**2 for i in range(N+1)]
    Y=[fmpz_poly(q),fmpz_poly([i*v for i,v in enumerate(q)])]
    z=fmpz_poly([0,1])
    M=fmpz_mat([[factorial(i)*y[n-i] for y in Y for i in range(k+1)] for n in range(a+1,N+k+1)])
    assert M.rank()==2*k+2
    K,r=fmpz_mat(M.tolist()[:L-a-1]).nullspace()
    assert r==s+1
    for j in range(r):
        b,c=[fmpz_poly([factorial(i)*K[i+t*(k+1),j] for i in range(k+1)]) for t in range(2)]
        A=-(b*Y[0]+c*Y[1]).truncate(a+1)
        assert A
        rows=[]
        for _ in range(s+6):
            v=A+b*Y[0]+c*Y[1]
            assert v and not v.truncate(L)
            rows.append([x(-1) for x in (A,b,c)])
            A,b,c=A.derivative()*z*z,b.derivative()*z*z-N*N*z*c,c.derivative()*z*z+z*b+(2*N*z+1)*c
        assert fmpz_mat(rows).rank()==3


if __name__=='__main__':
    count=0
    for k in range(3,14):
        for N in (4*k,7*k):
            for s in (0,1,k//2):
                check(N,k,s)
                count+=1
    print(count,'OK')
