from math import factorial,comb,prod


def val(n,p):
    t=0
    while n%p==0:
        n//=p
        t+=1
    return t


def check(p,r,M):
    w=(factorial(p-1)+1)//p
    h=[pow(i,-1,p) for i in range(1,r+1)]
    A=(4*(w-sum(h))**2+2*sum(i*i for i in h))%p
    checked=up=down=0
    for m in range(2,M+1):
        if any(val(2*m-j,p)>=j+1-(j+1)//p for j in range(3,m,2)):
            continue
        n=m*p+r
        z=s=1
        for j in range(m):
            z=z*prod(range(n-(j+1)*p+1,n-j*p+1))//(p*(j+1))
            s+=z*z
        delta=val(s,p)-val(comb(2*m,m),p)
        a=val(2*m-1,p)
        if a<2:
            assert delta==0
        elif a==2:
            assert delta>=0 and (delta>0)==((32*((2*m-1)//(p*p))+A)%p==0)
        elif A:
            assert delta==2-a
        else:
            continue
        checked+=1
        up+=delta>0
        down+=delta<0
    return checked,up,down


if __name__=='__main__':
    for p in [5,7,11,13]:
        print(p,tuple(map(sum,zip(*(check(p,r,200) for r in range(p)))),),flush=True)
