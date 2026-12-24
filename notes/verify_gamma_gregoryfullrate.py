from flint import fmpq
from math import comb,factorial
from sympy import primerange

def check(c,N):
    g=[fmpq(0)]
    q=[]
    for i in range(N+1):
        x=sum((-1)**i*u*comb(j,i) for j,u in enumerate(c))
        q.append(fmpq(x)-sum(q[h]/(i-h+1) for h in range(i)))
        if i:g.append(g[-1]+q[-1]/i)
    total=tail=zero=0
    for p in primerange(3,50):
        for n in range(p,N+1):
            b,s=divmod(n,p)
            t,r=divmod(b,p-1)
            h=b+t
            if b%p==0 or s==p-1:continue
            power=p*p
            e=2
            while power<=n and n%power>=(e+1)*(p-1):power*=p;e+=1
            if power<=n:continue
            def moment(j):
                return sum(u*pow(i+1,j,p) for i,u in enumerate(c))
            v=(-1)**r*moment(r)*pow(b*factorial(r),-1,p)
            for j in range(r+s-p+2):
                if j==0:tail+=1
                k=r+1-j
                w=sum(u*(-1)**l*comb(k,l)*pow(i+1+l,r+1,p)
                      for i,u in enumerate(c) for l in range(k+1))
                v-=w*pow((j-r-1)*factorial(r+1),-1,p)*(-1)**(r+1)
            val=g[n]*(-p)**(h+1)
            assert val.q%p!=0 and (v+int(val.p)*pow(int(val.q),-1,p))%p==0,(c,n,p,v%p,int(val.p)%p,int(val.q)%p)
            total+=1
            zero+=int(v%p==0)
    return total,tail,zero

if __name__=='__main__':
    print(tuple(map(sum,zip(*(check(c,390) for c in ([1],[0,0,1],[2,-3,5],[1,-1,0,-1,1]))))))
