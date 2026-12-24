from flint import fmpz_mat, fmpz_poly
from math import comb,factorial,lcm

def check(N,m,k):
    d=N-m
    L=4*k+3
    assert d>L
    q=[factorial(i)*comb(N,i)**2 for i in range(N+1)]
    D=lcm(*range(1,N+k+2))
    Y=[fmpz_poly([D]),fmpz_poly([D*v for v in q]),fmpz_poly([D*i*v for i,v in enumerate(q)]),fmpz_poly([D*v//(i-d) if i!=d else 0 for i,v in enumerate(q)])]
    A=fmpz_mat([[int(y[n-i]) if n>=i else 0 for y in Y for i in range(k+1)] for n in range(L)])
    kernel,nullity=A.nullspace()
    assert nullity==1
    p=[fmpz_poly([kernel[j*(k+1)+i,0] for i in range(k+1)]) for j in range(4)]
    z=fmpz_poly([0,1])
    assert p[0] and p[3]
    rows=[]
    for t in range(4*k+10-L):
        F=sum(x*y for x,y in zip(p,Y))
        assert all(F[j]==0 for j in range(L))
        assert F(-1)%factorial(L)==0
        rows.append([x(-1) for x in p])
        a,b,c,h=p
        p=[x.derivative()*z*z+y for x,y in zip(p,[0,-N*N*z*c+z*h,z*b+(2*N*z+1)*c,d*z*h])]
    assert fmpz_mat(rows).rank()==4

if __name__=='__main__':
    count=0
    for k in range(1,10):
        for m in [1,2,k,k+1,2*k+1]:
            check(4*k+5+m,m,k)
            count+=1
    print(count,'OK')
