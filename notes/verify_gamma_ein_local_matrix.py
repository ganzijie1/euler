"""Use the original series and its polynomial differential transform."""
from math import factorial, prod, comb
from sympy import Matrix

def window(d,m):
    size = 2*d+2
    a = [0]
    b = 1
    for n in range(1,m+size):
        a.append(a[-1]+b)
        b = 1-n*b
    def row(n):
        t = [factorial(n)//factorial(n-j) if n>=j else 0 for j in range(d+1)]
        return t + [v*a[n-j] if v else 0 for j,v in enumerate(t)]
    # The derivative uses earlier rows through multiplication by (1+x)^(d+1).
    def transformed(n):
        out = [0]*size
        for i in range(min(d+1,n)+1):
            scale = comb(d+1,i)*factorial(n)//factorial(n-i)
            for j in range(d+2):
                weight = scale*comb(d+1,j)*(-1)**(d+1-j)
                out = [v+weight*w for v,w in zip(out,row(n-i+j))]
        return out
    return Matrix([func(n) for func in (row,transformed) for n in range(m,m+d+1)])

def check():
    for d in range(11):
        target = prod(factorial(j) for j in range(d+1))**4
        for m in (0,1,2,5,14,33):
            A = window(d,m)
            assert abs(A.det(method='domain-ge')) == target
            V = A.inv(method='DM')
            assert all(t.is_Integer for t in factorial(d)**3*V)
            assert all(t.is_Integer for t in factorial(d)**2*V[d+1:,:])
        print(d, target)

if __name__ == "__main__":
    check()
