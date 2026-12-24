from math import comb, factorial, lcm, gcd
from fractions import Fraction
from flint import fmpz_mat, fmpz_poly


def check(N,k,s):
    a=N-3*k
    L=N-s
    f=factorial
    q=[f(i)*comb(N,i)**2 for i in range(N+1)]
    D=lcm(*range(1,N+1))
    z=fmpz_poly([0,1])
    Y=[fmpz_poly([D*v for v in q]),fmpz_poly([D*i*v for i,v in enumerate(q)]),
       fmpz_poly([D*v//(i-N) for i,v in enumerate(q[:-1])])]
    rows=[]
    common=1
    for n in range(a+1,N+k+1):
        v=[Fraction(int(y[n-i])*f(i),D*f(n)) for y in Y for i in range(k+1)]
        den=lcm(*(t.denominator for t in v))
        if n<L:
            assert comb(n,k)*lcm(*range(1,4*k+1))**2%den==0
            rows.append([int(t*den) for t in v])
        else:
            common=lcm(common,den)
    kernel,r=fmpz_mat(rows).nullspace()
    assert r==s+4
    for col in [0,r-1]:
        g=gcd(*(int(kernel[i,col]) for i in range(3*k+3)))
        p=[fmpz_poly([f(i)*int(kernel[j*(k+1)+i,col])//g for i in range(k+1)]) for j in range(3)]
        A=-sum(x*y for x,y in zip(p,Y)).truncate(a+1)
        assert A and p[-1]
        mat=[]
        for _ in range(s+10):
            v=A+sum(x*y for x,y in zip(p,Y))
            assert not v.truncate(L)
            assert (common*v(-1))%(D*f(L))==0
            mat.append([A(-1)]+[x(-1) for x in p])
            b,c,h=p
            A=A.derivative()*z*z
            p=[x.derivative()*z*z+y for x,y in zip(p,[-N*N*z*c+z*h,z*b+(2*N*z+1)*c,N*z*h])]
        assert fmpz_mat(mat).rank()==4


if __name__=='__main__':
    count=0
    for k in range(5,13):
        for s in [0,1,k-4]:
            for N in [7*k,11*k]:
                check(N,k,s)
                count+=1
    print(count,'OK')
