from verify_gamma_bt_binetedge import edge, moments
from sympy import primerange


def corner(c,p):
    n=(p-1)//2
    mod=p*p
    f=[]
    for x in c[n:p]:
        a=p*p*x
        f.append(a.numerator*pow(a.denominator,-1,mod)%mod)
    inv=pow(f[0],-1,mod)
    v=[inv]
    for j in range(1,n):
        v.append(-inv*sum(f[i]*v[j-i] for i in range(1,j+1))%mod)
    return v[-1]


if __name__=='__main__':
    c=moments(510)
    extra=[]
    for p in primerange(5,510):
        n=(p-1)//2
        x=corner(c,p)
        assert (4*x+(n%2))%p==0
        if p<74:
            q=edge(n,c)
            y=9/(p*p*(18*q-11))
            assert (int(y.p)-int(y.q)*x)%(p*p)==0
        if not x:
            extra.append(p)
    print('p^4 or more',extra)
