"""Build the integral parameter lattice directly, using the value constraints."""
from fractions import Fraction as Q
from math import comb,factorial,gcd,lcm,isqrt
from sympy import Matrix,primerange
from sympy.matrices.normalforms import hermite_normal_form as hnf

def lattice(n):
    H=[Q(0)]
    for j in range(1,n+1):
        H.append(H[-1]+Q(1,j))
    rows=[]
    for j in range(n+1):
        c = comb(n,j)**2
        rows.append(((2*c*(H[n-j]-H[j])).denominator,c*factorial(j)))
    return H,rows

def integral_basis(n,k,H,rows):
    basis=Matrix.eye(k+1)
    for j,(mod,w) in enumerate(rows):
        if mod==1:
            continue
        vals=[int(x)%mod for x in Matrix([[j**i for i in range(k+1)]])*basis]
        for i in range(k+1):
            for l in range(i+1,k+1):
                while vals[l]:
                    delta=vals[i]//vals[l]
                    basis[:,i],basis[:,l]=basis[:,l],basis[:,i]-delta*basis[:,l]
                    vals[i],vals[l]=vals[l],vals[i]%vals[l]
        basis[:,0]=basis[:,0]*(mod//gcd(mod,vals[0]))
        basis=hnf(basis)
    A=[]
    B=[]
    for i in range(k+1):
        A.append(sum(w*((2*H[n-j]-H[j])*j**i+(i*j**(i-1) if i else 0)) for j,(_,w) in enumerate(rows)))
        B.append(sum(w*j**i for j,(_,w) in enumerate(rows)))
    M=Matrix([A,B])*basis
    assert all(x.is_Integer for x in M)
    return hnf(Matrix([[int(z) for z in row] for row in M.tolist()]))

def run():
    count=0
    for n in range(3,28):
        H,rows=lattice(n)
        for k in sorted({2,3,max(n//3,2),max(n//2,2),n+1}):
            M=integral_basis(n,k,H,rows)
            I=int(M.det())
            m=lcm(*(int(x.q) for x in M.inv()*Matrix([7,11])))
            assert lcm(*range(1,n+1))**2%I==0 and I%m==0
            for p in primerange(max(isqrt(n)+1,3),n+1):
                h,s=divmod(n,p)
                if p==11 or H[h].numerator%p==0:
                    continue
                F=sum(Q((-1)**i,factorial(i)) for i in range(s+1))
                e=2 if k<=s or (k==s+1 and F.numerator%p==0) else 1
                for v in [I,m]:
                    assert v%p**e==0 and v%p**(e+1)!=0,(n,k,p,M)
                count+=1
    print(count,"local exponents checked")

if __name__=="__main__":
    run()
