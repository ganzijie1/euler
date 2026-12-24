from math import factorial, isqrt
from flint import fmpq, fmpq_mat, arb, ctx
from sympy import primerange

ctx.prec=180
x=(arb(10).sqrt()-2)/2
def g(v):
    return v*v.log()
v=g(3+x)-g(2+x)-g(x)-g(1-x)
assert v<arb('2.801')
assert 2*arb(2).sqrt()-arb('2.801')>arb('0.027')
print('maximum',v)

def check(m):
    idx=list(range(m,2*m+1))
    h=fmpq.harmonic
    if m<35:
        G=fmpq_mat([[fmpq(1,i+j+1) for i in idx] for j in idx]).inv()
        for i,j in enumerate(idx):
            r=fmpq(factorial(j+2*m+1),factorial(j+m)*factorial(j-m)*factorial(2*m-j))
            assert G[i,i]==r*r/(2*j+1)
    X=[2*j*h(j)-j*h(j*j-1)-1 for j in idx]
    count=0
    for p in primerange(2*m+1,4*m*m):
        pred=fmpq(0)
        prev=0
        for j,y in zip(idx,X):
            t=(j*j-1)//p
            if t!=prev:
                pred=h(t)
                prev=t
            assert (p*y+j*pred).numerator%p==0
            count+=1
    print('m',m,'local identities',count)

def propagate(m,rate):
    bound=1<<int(rate*m)
    forced=set()
    for i in reversed(range(m,2*m)):
        prod=1
        for p in primerange(i*i,(i+1)**2):
            if all(isqrt(l*p) in forced for l in range(2,(4*m*m-1)//p+1)):
                prod*=p
                if prod>bound:
                    forced.add(i)
                    break
    prod=1
    for p in primerange(4*m*m//5+1,m*m):
        if all(isqrt(l*p) in forced for l in range(2,(4*m*m-1)//p+1)):
            prod*=p
            if prod>bound:
                break
    print('m',m,'bit threshold',int(rate*m),'forced cells',len(forced),'B forced zero',prod>bound)
    return prod>bound

if __name__=='__main__':
    for m in [5,11,23,37]:
        check(m)
    for m in [50,100,250,500]:
        assert propagate(m,2)

