from math import gcd,prod
import mpmath as mp
mp.mp.dps=400
def step(B,i,x):
    b=B[i]
    f=[1]
    for c in B:
        f=[u-c*v for u,v in zip([0]+f,f+[0])]
    r=len(B)
    from math import comb
    m=[f[j]+(-1)**(r-1)*comb(r-1,j) for j in range(r)]
    t=[0]
    for a in x[:-1]:
        t.append(b*t[-1]-a)
    den=(-1)**(r-1)*(b+1)**(r-1)
    u=x[-1]-sum(a*y for a,y in zip(m,t))-b*t[-1]
    w=[b**j*u+den*y for j,y in enumerate(t)]
    g=gcd(*w)
    return [y//g for y in w]
def reverse(n,r):
    B=[n,n]+[2*n]*(r-2)
    x=[0]*(r-1)+[1]
    for i in reversed(range(r)):
        while B[i]:
            B[i]-=1
            x=step(B,i,x)
    return x
if __name__=='__main__':
    for r in (4,5):
        for n in (100,200,400,800):
            x=reverse(n,r)
            if r==4:
                z=mp.mpf(x[0])/(x[0]-x[1])-mp.e*mp.e1(1)
            else:
                z=mp.mpf(-x[1]-x[0])/(x[2]+x[1]+x[0])+mp.euler
            a,b=(x[0],x[0]-x[1]) if r==4 else (x[1]+x[0],x[2]+x[1]+x[0])
            q=abs(b)//gcd(a,b)
            print(r,n,mp.nstr(z,9),int(mp.log10(q))+1,mp.nstr(mp.log10(abs(z)*q),9))
