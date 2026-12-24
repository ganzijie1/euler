from math import comb,gcd,isqrt
from sympy import nextprime


def choose(p,a,h,J):
    d=p**a
    l=(h-2)//d+a+1
    b=2*h//J+1
    if b==p:
        b+=1
    j=b*J
    assert 2*h<j<=6*h and j%p
    ks=[]
    if p**10>d:
        seen=set()
        for u in range(1,d):
            if u%p==0:
                continue
            v=j*pow(u,-1,d)%d
            k=(u*v-j)//d
            if k>0 and k%p not in seen:
                seen.add(k%p)
                ks.append(k)
            if len(ks)==l:
                break
    else:
        P,r=1,0
        while P<=l:
            P*=p
            r+=1
        S=p**((a+r+1)//2)
        D,H=d*P,d//S
        mod=8 if p==2 else p
        w=4*P+(-j-4*P)%mod
        for i in range(l):
            y=(-j-d*i)*pow(w,-1,D//S)%(D//S)
            u0=1
            while mod<D//S:
                step=mod if p!=2 else mod//2
                u0=next(u0+step*z for z in range(p) if ((u0+step*z)**2-y)%(mod*p)==0)
                mod*=p
            mod=8 if p==2 else p
            assert (u0*u0*w+j+d*i)%(D//S)==0
            x=(H+1)//2
            st=S*w
            base=(j+d*i)*pow(u0,-1,D)+x*st
            target=(base//D+1)*D+(d+1)//2
            x+=(target-base+st-1)//st
            assert x<H
            u=u0+S*x
            v=(j+d*i)*pow(u,-1,D)%D
            assert d<=2*u<=2*d and d<=2*v<=2*d
            k=(u*v-j)//d
            assert k>0 and k%P==i
            ks.append(k)
    assert len(ks)==l
    mat=[[comb(k,r)%d for k in ks]+[int(r==0)] for r in range(l)]
    for i in range(l):
        piv=next(t for t in range(i,l) if mat[t][i]%p)
        mat[i],mat[piv]=mat[piv],mat[i]
        inv=pow(mat[i][i],-1,d)
        mat[i]=[x*inv%d for x in mat[i]]
        for r in range(l):
            if r!=i:
                mat[r]=[(x-mat[r][i]*y)%d for x,y in zip(mat[r],mat[i])]
    c=[row[-1] for row in mat]
    c[0]+=1-sum(c)
    assert sum(c)==1
    for t in range(1,l):
        assert sum(x*comb(k,t) for x,k in zip(c,ks))%d==0
    assert j+d*max(ks)<=d*d
    if d<=1000:
        for t in range(h-1):
            assert sum(x*sum(comb(j-1+d*z,t) for z in range(k)) for x,k in zip(c,ks))%d==0


if __name__=='__main__':
    for p,a in [(101,1),(17,2),(2,24),(3,18),(5,16),(7,14)]:
        d=p**a
        for h in [d,2*d,3*d-1]:
            for start in [h,2*h]:
                choose(p,a,h,int(nextprime(start)))
        print(p,a,'passed',flush=True)
    for h in range(2,401):
        b=isqrt(3*h)+1
        for i in range(1,h):
            val=0
            for k in range(b+1,b+i+1):
                val=gcd(val,k**i-b**i)
                if val==1:
                    break
            assert val==1
    print('gcd passed')
