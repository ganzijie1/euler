from flint import arb,ctx,fmpz_mat
from math import gcd


def C(n,b):
    return sum(arb(n-2*j)/n*(arb.pi()*(j*b%n)/n).cot()
               for j in range(1,(n+1)//2))


def check(P):
    A=[a for a in range(1,P//2+1) if gcd(a,P)==1]
    B=[b for b in range(1,P,2) if gcd(b,P)==1]
    rows=[]
    for b in B:
        c=(P-b)//2
        row=[0]*len(A)
        def add(t,w):
            t%=P
            if t>P//2:
                w=-w
                t=P-t
            row[A.index(t)]+=w
        add(b,4*b)
        add(c,b)
        add(2*b,-2*b)
        add(min(b,P-b),-2*min(b,P-b))
        add(c,2*c)
        rows.append(row)
        err=C(2*P,b)-4*C(P,b)-C(P,c)+2*C(P,2*b)
        assert abs(err)<arb('1e-36')
    assert fmpz_mat(rows).det()%2==1
    first=min(max(b,(P-b)//2) for b in B)
    assert first==P//3+1
    print(P,len(A),first)


if __name__=='__main__':
    ctx.prec=192
    for P in (25,49,121,125,169,289):
        check(P)
