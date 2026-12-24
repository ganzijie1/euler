from flint import fmpq_poly as P,fmpq as Q
from math import factorial as fac,comb
count=0
y=P([0,1])
one=P([1])
for L in range(3,32):
    t=P([0]+[Q(1,i) for i in range(1,L+2)])
    H=y*t
    A=(L+1)*((one-y)*t-y)
    D=lambda f: (one-y)*f.derivative()
    for d in range(1,min(6,L)):
        for k in range(1,d+1):
            v=[sum(Q((-1)**(j-1)*j**(d-k)*x**j,fac(j)) for j in range(1,L+1)) for x in range(L+1)]
            b=[]
            while len(v)>1:
                v=[q-p for p,q in zip(v,v[1:])]
                b.append(v[0])
            G=P([(-1)**(L-i-1)*b[L-i-1] for i in range(L)])
            R=((one-y)*(one-t)**d*G).truncate(L)
            assert R.truncate(d)
            for a in range(d):
                R=(H*D(R)-(A+a*D(H))*R).truncate(L)
            assert not R
            count+=1
print(count,'joint reverse differential identities checked')
