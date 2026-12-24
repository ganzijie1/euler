from flint import arb,ctx
from math import factorial
from sys import argv
limit=int(argv[1]) if len(argv)>1 else 300
ctx.prec=5*factorial(limit).bit_length()+512
I=arb(1).exp()*arb(1).expint(1)
G=I
T=0
F=1
records=[(0,)]*3
counts=[0]*3
for n in range(1,limit+1):
    T+=(-1)**(n-1)*F
    F*=n
    I=(1-I)/n
    if n<10: continue
    x=I
    prev,q,j=0,1,0
    old,p=1,0
    while q<=F*F:
        x=1/x
        digit=x.floor().unique_fmpz()
        assert digit is not None
        a=int(digit)
        assert a>0
        band=0 if q*q<F else 1 if q<F else 2
        records[band]=max(records[band],(a,n,j,q.bit_length()))
        counts[band]+=1
        if (n,j) in ((277,209),(263,578),(281,1877)):
            v=q*T+(-1)**n*p*F
            bnd=q*abs(v-G*q)/F
            assert bnd*(a+2)>1 and bnd*a<1
            print(n,j,a,q.bit_length(),F.bit_length(),abs(v).bit_length(),
                  bnd.str(12),(arb(q)*abs(v)/F).str(12),flush=True)
        x-=a
        prev,q=q,a*q+prev
        old,p=p,a*p+old
        j+=1
    if n in (50,100,200,limit):
        print(n,counts,records,flush=True)
