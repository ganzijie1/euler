from flint import fmpz_mat
from fractions import Fraction as F
from math import comb,lcm,factorial

def test(m,k,u,v,d):
    H=(k+1)*m
    L=lcm(*range(1,k+1))
    B=factorial(m)*v**m*factorial(k)**m*L**(m+1)
    t=F(-u*d,v)
    M=[]
    leading=F(1)
    for i in range(k+1):
        row=[]
        series=[F(0)]*(H+1)
        for j in range(k+1):
            b=m-1+(i==j)
            q=[F(1)]+[F(0)]*b
            for h in range(k+1):
                if h==j: continue
                a=m+(h==i)
                z=[F((-1)**r*comb(a+r-1,r),(j-h)**(a+r)) for r in range(b+1)]
                q=[sum(q[r]*z[l-r] for r in range(l+1)) for l in range(b+1)]
            p=[q[b-r]/factorial(r) for r in range(b+1)]
            if j==i: leading*=B*p[-1]
            val=sum(B*x*t**r for r,x in enumerate(p))
            assert val.denominator==1
            row.append(int(val))
            for r,x in enumerate(p):
                for n in range(r,H+1):
                    series[n]+=x*F(j**(n-r),factorial(n-r))
        M.append(row)
        assert not any(series[:-1]) and series[-1]==F(1,factorial(H))
    assert int(fmpz_mat(M).det())==leading*t**H

if __name__=='__main__':
    for m in range(1,6):
        for k in range(1,7):
            for u,v,d in [(1,3,2),(7,9,13)]:
                test(m,k,u,v,d)
    print(60,'ok')
