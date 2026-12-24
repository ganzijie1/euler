from flint import fmpq, fmpq_series as fmpq_poly,ctx
from sympy import primerange

def first(p):
    h=[0]
    for k in range(1,p):
        h.append((h[-1]+pow(k,-1,p))%p)
    for a in range(1,p):
        if h[(p-1)//a]:
            return a,h[(p-1)//a]

def check(p,j,a):
    ctx.cap=p**(j+1)
    q=p**j
    m=p*q
    A=fmpq_poly([fmpq(1,i+1) for i in range(m)])
    z=fmpq_poly([0,1])
    C=q*(1-z)**(a-1)*(1-(1-z)**q)
    Q=C/A
    s=fmpq(0)
    for i in range(1,m):
        W=q*(a*int(i%a==0)-(a+q)*int(i%(a+q)==0))
        val=(W-Q[i])/i
        assert int(val.q)%p
        s+=val
    return int(s.p)*pow(int(s.q),-1,p)%p

if __name__=='__main__':
    for p in (5,7,11,13,17,19,23):
        for j in (1,2):
            if p<3*j+2 or p**(j+1)>1500:continue
            a,r=first(p)
            assert check(p,j,a)==r
            assert check(p,j,1)==0
            print(p,j,a,r)
    print([(p,first(p)) for p in primerange(5,5000) if first(p)[0]>2])
