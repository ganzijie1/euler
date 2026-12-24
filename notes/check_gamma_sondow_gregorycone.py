from fractions import Fraction as F
from math import factorial
from check_gamma_sondow_balancecone import columns


def times(poly,k):
    out=[F(0)]*(len(poly)+1)
    for i,a in enumerate(poly):
        out[i]+=a*(k-i//2)
        out[i+1]+=a
    return out


def check(n):
    d=[1]
    G=0
    for j in range(1,n+1):
        e=[0]*(j+1)
        for i,a in enumerate(d):
            e[i]+=a*j
            e[i+1]-=a
        G+=sum(F(a,i+2) for i,a in enumerate(d))/(factorial(j)*j)
        d=e
    p=sum(F(a,i+1) for i,a in enumerate(d))/factorial(n)
    low=[0]*n
    up=[0]*(n+1)
    for k in range(1,n+1):
        quotient=[d[0]//k]
        for i in range(1,n):
            quotient.append((d[i]+quotient[-1])//k)
        a=sum(F(v,j+2) for j,v in enumerate(quotient))
        g=[1]
        h=[0,1]
        for j in range(1,n+1):
            if j!=k:
                g=times(g,j)
                h=times(h,j)
        low=[v+k*a*w for v,w in zip(low,g)]
        up=[v+(a+p*factorial(n))*w for v,w in zip(up,h)]
    C=list(columns(n))
    for s,co,b in ((1,low,G),(-1,up,-G-p/n)):
        assert min(co)>=0
        w=[v/F(factorial(n-i//2)**2) for i,v in enumerate(co)]
        residues=[sum(v*C[i][0][j] for i,v in enumerate(w)) for j in range(n)]
        assert residues==[s*((i==1)-(i==0)) for i in range(n)]
        assert sum(v*C[i][1] for i,v in enumerate(w))==b
    return G,G+p/n


if __name__=='__main__':
    for n in range(1,51):
        a,b=check(n)
        if n<=5 or n%10==0:
            print(n,float(a),float(b),a.denominator.bit_length(),b.denominator.bit_length())
