from math import comb, prod
from fractions import Fraction as Q
from check_gamma_quantum_convcarry import val


def audit(p,r,nmax):
    factor=[1]
    for i in range(nmax):
        factor.append(factor[-1]*prod(p*i+r+j for j in range(1,p+1) if (r+j)%p))
    g=[Q(1,z*z) for z in factor]
    diff=[]
    while g:
        diff.append(g[0])
        g=[a-b for a,b in zip(g[1:],g)]
    for m in range(1,nmax+1):
        n=p*m+r
        z=s=1
        for j in range(m):
            z=z*prod(range(n-(j+1)*p+1,n-j*p+1))//(p*(j+1))
            s+=z*z
        u=sum(diff[j]*Q(comb(m,j)**2,comb(2*m,j)) for j in range(m+1))
        assert u==Q(s,comb(2*m,m)*factor[m]**2)
        d=diff[m]
        assert val(abs(d.numerator),p)-val(d.denominator,p)>=m-m//p


def variance(p,k):
    states={0:(1,0,0)}
    for _ in range(k):
        nxt={0:[0,0,0],1:[0,0,0]}
        for c,(size,x,y) in states.items():
            for d in range(p):
                a=(2*d+c)//p
                b=2*d+a*(p-1)
                nxt[a][0]+=size
                nxt[a][1]+=x+b*size
                nxt[a][2]+=y+2*b*x+b*b*size
        states=nxt
    n,x,y=map(sum,zip(*states.values()))
    return Q(n*y-x*x,n*n*(p-1)**2*k)


if __name__=='__main__':
    for p in (5,7,11,13):
        for r in range(p):
            audit(p,r,18)
        target=Q(13*(p+1),12*(p-1))
        assert abs(variance(p,1000)-target)<Q(1,500)
        print(p,float(variance(p,1000)),float(target))
