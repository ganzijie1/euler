from math import comb, gcd, lcm
from fractions import Fraction as F
from flint import nmod_mat

def check():
    p = 1000003
    M = 12*(113+5)
    H = H2 = F(0)
    C = [F(0)]
    for n in range(1,M+1):
        H += F(1,n)
        B = H2 + F(1,n)+F(1,2*n*n)
        C.append(H-F(1,2*n)-F(97*n+35*n**3,288)*B+F(1,32*n*n)-F(35,1728))
        H2 += F(1,n*n)
    c = [v.numerator*pow(v.denominator,-1,p)%p for v in C]
    for n in range(1,M-3):
        r = n+2
        assert sum((-1)**i*comb(4,i)*C[n+i] for i in range(5)) == F(
            -6*r**6+40*r**4-61*r*r+6,(r*(r*r-1)*(r*r-4))**2)
    def f(a,n):
        return sum((-1)**i*comb(4,i)*(c[n+i]-c[a*(n+i)]) for i in range(5))%p
    cols = [(a,m,i) for a in (2,3,4) for m in range(1,13) if 12%(a*m)==0
            for i in range(5*m-3)]
    rows = []
    for x in range(1,114):
        vals = [f(a,m*x+i) for a,m,i in cols]
        rows.append([x**j*t%p for j in range(3) for t in vals])
    ranks = [nmod_mat([row[:len(cols)*j] for row in rows],p).rank() for j in (1,2,3)]
    print(len(cols),ranks)
    assert ranks==[65,112,113]

def mesh(M):
    D = 576*lcm(*range(1,M+1))**2
    H = H2 = 0
    c = [0]
    for n in range(1,M+1):
        H += D//n
        B = H2 + D//n + D//(2*n*n)
        c.append(H-D//(2*n)-(97*n+35*n**3)*(B//288)+D//(32*n*n)-35*D//1728)
        H2 += D//(n*n)
    index = 0
    for n in range(M//8,M//2-3):
        f = sum((-1)**j*comb(4,j)*(c[n+j]-c[2*(n+j)]) for j in range(5))
        r = n+2
        assert f*16*(r*(r*r-1)*(r*r-4)*(4*r*r-1)*(4*r*r-9))**2 == D*15*(
            4624*r**6-9152*r**4+1981*r**2+1332)
        index = gcd(index,f)
    assert index==gcd(*c)==6
    print('M',M,'mesh verified')

if __name__=='__main__':
    check()
    for k in range(7,14):
        mesh(2**k)
