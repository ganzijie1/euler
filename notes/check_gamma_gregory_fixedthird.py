from flint import fmpq, fmpq_poly as Poly, fmpz
from math import log, lgamma


def vp(z,p):
    if not z:
        return 10**9
    def count(x):
        v=0
        while not x%p:
            x//=p
            v+=1
        return v
    return count(z.p)-count(z.q)


def series(num,den,n):
    a=Poly([1/den[0]])
    k=1
    while k<n:
        k=min(n,k*2)
        a=(a*(2-(den.truncate(k)*a).truncate(k))).truncate(k)
    return (num*a).truncate(n)


def check(n,c):
    x=Poly([1,-1])
    C=Poly(c)(x)
    Q=series(C,Poly([fmpq(1,j+1) for j in range(n+1)]),n+1)
    S=[fmpq(0)]
    for i in range(1,n+1):
        S.append(S[-1]+Q[i]/i)
    print(c,[(j,round(log(int(S[j].q))/lgamma(j+1),5)) for j in (100,250,500,n)])
    for p in (3,5,7,11,13,17,19,23,29,31):
        d=(1-x**p)//Poly([0,1])
        R=(p*C)%d
        pole=series(R,d,n+1)
        t=fmpq(0)
        h=0
        for i in range(1,n+1):
            t+=pole[i]/i
            assert 2*(p-1)*vp(Q[i]-pole[i],p)>=-i
            h=max(h,i//(2*(p-1))+vp(fmpq(i),p))
            assert vp(S[i]-t,p)>=-h
            if vp(t,p)<-h:
                assert vp(S[i],p)==vp(t,p)


if __name__=='__main__':
    for row in ([1],[0,2,0,-1],[-1,1],[1,-2,1]):
        check(1000,row)
