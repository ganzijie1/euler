from math import comb,lcm
from fractions import Fraction as Q
from flint import fmpz_mat
from sympy import factorint


def check(d,den,width):
    a=[(-1)**(r+1)*sum((-1)**k*comb(d+1,k)*(r-2*k)**d
                        for k in range(r//2+1)) for r in range(1,2*d+2)]
    rows=[]
    for k in range(1,den+1):
        if den%k:
            continue
        for i in range(1,k*width-2*d,2):
            row=[0]*(den*width-1)
            for r,c in enumerate(a):
                row[(i+r)*(den//k)-1]=c
            rows.append(row)
    h=fmpz_mat(rows).hnf().tolist()
    def order(i):
        target=[Q(0)]*(den*width-1)
        for r in range(d+3):
            target[(i+r)*den-1]=Q((-1)**r*comb(d+2,r))
        m=1
        for row in h:
            start=next((j for j,c in enumerate(row) if c),None)
            if start is None:
                break
            if target[start]:
                u=target[start]/int(row[start])
                m=lcm(m,u.denominator)
                for j,c in enumerate(row):
                    if c:
                        target[j]-=u*int(c)
        return m if not any(target) else 0
    print(d,den,width, [factorint(order(i)) for i in (1,2)],flush=True)


if __name__=='__main__':
    for d in (2,4,6,8):
        check(d,12,2*d+8)
