from sympy import primerange
from flint import fmpz_mat
from itertools import product

def test(c,a):
    r=len(c)-1
    assert abs(c[0])==abs(c[-1])==1 and sum(c)==0
    b=max(2*(a+2*r),2*r*r)
    def vp(p):
        u=[0]*(b+1)
        for j in range(p,b+1,p):
            u[j]=1+u[j//p]
        return [sum(z*u[n+i] for i,z in enumerate(c)) for n in range(a,b-r+1)]
    A=fmpz_mat([vp(p) for p in primerange(1,b+1)]).transpose()
    H=A.hnf()
    assert all(H[j,j]==1 for j in range(A.ncols())),(c,a)
    return b

if __name__=='__main__':
    cases=[(1,)+v+(-1-sum(v),) for r in range(1,7)
           for v in product(range(-1,2),repeat=r-1) if abs(1+sum(v))==1]
    cases.extend([(1,-3,3,-1),(1,-4,6,-4,1),(1,-1,-1,1,-1,1,1,-1)])
    out=[test(c,a) for c in cases for a in (1,(len(c)-1)**2)]
    print(len(out),max(out))
