from fractions import Fraction as F
from math import comb, factorial
from check_gamma_gregory_central import matrix


def verify():
    n=128
    lo,hi=32,97
    w,r=matrix(n,lo,hi)
    use=[]
    for i,row in enumerate(w.tolist()):
        v=list(map(int,row))
        q=sum(v)
        b=int(r[i,0])
        if q and (not use or q*use[0][1]!=b*use[0][0]):
            use.append((q,b,v))
        if len(use)==2:
            break
    assert abs(use[0][0]*use[1][1]-use[1][0]*use[0][1])==84
    for q,b,v in use:
        num=den=1
        for prime in range(2,hi+1):
            if any(prime%d==0 for d in range(2,prime)):
                continue
            total=0
            for i,z in enumerate(v,lo):
                while i%prime==0:
                    i//=prime
                    total+=z
            assert total==0
        poly=[sum(z*comb(m-1,k)*(-1)**k for m,z in enumerate(v,lo)) for k in range(hi)]
        terms=[]
        for k in range(2*n+1):
            terms.append((poly[k] if k<hi else 0)-sum(x*F(1,k+1-j) for j,x in enumerate(terms)))
        assert terms[0]==q and -sum(terms[j]/j for j in range(1,n+1))==b
        def bound(l):
            return sum(F(abs(z)*factorial(l-m)*factorial(m-2),9*(l+1)*factorial(l-1))
                       for m,z in enumerate(v,lo))
        center=-sum(terms[j]/j for j in range(n+1,2*n+1))
        radius=bound(2*n)
        assert abs(center)>radius and abs(center)+radius<bound(n)
        print(q,b,float(bound(n)),float(center),float(radius))


if __name__=='__main__':
    verify()
