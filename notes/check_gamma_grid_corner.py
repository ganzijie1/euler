from math import comb
from check_gamma_grid_pair import scaled


def verify(p,r):
    for a in range(p//(2*r)+1,p*(10*r+1)//(20*r*r)+1):
        u=pow(a,-1,p)
        v=min(u,p-u)
        if v<=a and (a+v)*r>p:
            break
    else:
        raise ValueError(p)
    h=[0]
    for i in range(1,(a*p+r)**2//p**3+1):
        h.append((h[-1]+pow(i,-1,p))%p)
    c=[(-1)**i*comb(2*a,a-i)%p for i in range(a+1)]
    def total(z):
        f=[(-1)**(z-t)*comb(2*z,z-t)*pow(t,2*(a*p+z),p)%p for t in range(-z,z+1)]
        entries=[(i*p+t,c[i]*f[t+z]%p) for i in range(1,a+1) for t in range(-z,z+1) if t]
        # Sum the step function using prefix sums on the full active support.
        from bisect import bisect_left
        tail=[0]
        for _,val in entries[::-1]:
            tail.append((tail[-1]+val)%p)
        tail.reverse()
        total=0
        for i,x in entries:
            for j in range(1,len(h)):
                index=bisect_left(entries,((p**3*j+i-1)//i,0))
                total+=x*tail[index]*(h[j]-h[j-1])
        return total%p,sum(f)%p
    base,_=total(1)
    full,mass=total(r)
    sign=1 if a*v%p==p-1 else -1
    k=(a*v+sign)//p
    delta=sign*(1 if a==v else 2)*c[a]*c[v]*pow(r,4*(a*p+r),p)*pow(k,-1,p)%p
    assert (full-mass*mass*base*pow(4,-1,p))%p==delta!=0
    print(p,r,a,v,sign,delta)


def counterexample():
    p,a=101,11
    b=pow(2,2*(a*p+2),p*p)
    c=[(-1)**i*comb(2*a,a-i)*pow(i,-1,p)%p for i in range(1,a+1)]
    diff=sum(x*x for x in c)-sum(c[i-1]*c[2*i-1] for i in range(1,a//2+1))
    assert (scaled(p,1,a,2)-(b-4)**2*scaled(p,1,a,1)+8*p*b*diff)%(p*p)==1212


if __name__=="__main__":
    counterexample()
    for r,pair in enumerate([(1663,2239),(3089,3499),(4451,5039),(4957,5923),
                             (7919,9281),(8423,11987)],4):
        for p in pair:
            verify(p,r)
