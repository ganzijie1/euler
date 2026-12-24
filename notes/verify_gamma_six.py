from fractions import Fraction as F
from math import gcd, lcm
from flint import nmod_mat

def g(n):
    return F(3*(7*(n+1)**2-1),16*(n*(n+1)*(n+2)*(2*n+1)*(2*n+3))**2)

def check(limit):
    H = H2 = F(0)
    C = [F(0)]
    for n in range(1, 8*limit+9):
        H += F(1,n)
        C.append(H-F(5,8*n)-F(1,4)-n*H2/4+F(1,24*n*n))
        H2 += F(1,n*n)
    for n in range(1,4*limit+3):
        assert sum(b*(C[n+i]-C[2*(n+i)]) for i,b in enumerate((1,-2,1))) == g(n)
    for T in range(4,limit+1):
        L = lcm(*range(1,8*T+8))
        vals = [g(n) for n in range(T,4*T+3)]
        D = lcm(*(v.denominator for v in vals))
        N = gcd(*(v.numerator for v in vals))
        assert (9*D)%(N*L*L)==0
    for k in range(6,12):
        M = 2**k
        T = M//8-1
        m = 1
        while 9*m < M:
            m *= 3
        m -= 1
        h = sum(b*(C[m+i]-C[3*(m+i)]) for i,b in enumerate((1,-2,1)))
        D = 24*lcm(*range(1,M+1))**2
        vals = [g(n)*D for n in range(T,4*T+3)]
        assert all(v.denominator==1 for v in vals+[h*D])
        N = gcd(*(v.numerator for v in vals))
        assert N==3 and gcd(N,int(h*D))==1
        print('M',M,'index before correction',N)
    p = 1000003
    def mod(v):
        return v.numerator*pow(v.denominator,-1,p)%p
    A = nmod_mat([[mod(g(m*x+i)*x**j) for m in (1,2) for i in range(3*m-1)
                   for j in range(3)] for x in range(1,22)],p)
    assert int(A.det())==740040
    print('differences',4*limit+2,'meshes',limit-3,'det',A.det())

if __name__=='__main__':
    check(256)
