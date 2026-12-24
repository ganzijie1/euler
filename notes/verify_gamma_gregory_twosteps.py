from flint import fmpz_poly, fmpq_poly, fmpq
from sympy import primerange
from math import factorial, comb, log

def ord2(a):
    a=abs(int(a))
    assert a
    return (a & -a).bit_length()-1

def check(p):
    N=p-1
    J=N-2
    assert J%32==0 and p%15==11
    assert all(n+ord2(n)<J+ord2(J) for n in range(1,N+1) if n!=J)
    P=fmpz_poly([1])
    for j in range(1,N+1):
        P*=fmpz_poly([j,-1])
    F=fmpq_poly([0]+[-fmpq(P[i],i*factorial(N)) for i in range(1,N+1)])
    b=40
    x=49*p//4100
    assert (b+1)*(x+6)<p
    vals=[]
    for h in (1,2):
        s=sum((-1)**(3-i)*comb(3,i)*(F((b+1)*(x+h*i))-F(b*(x+h*i))) for i in range(4))
        vals.append(ord2(s.p)-ord2(s.q))
    assert vals[0]==3-J-ord2(J)
    assert vals[1]>=1-N//2-int(log(N,2))
    print(p, vals)

for p in list(p for p in primerange(600,6000) if p%32==3 and p%15==11)[:3]:
    check(p)
