from verify_gamma_orbit_threshold import loss
from sympy import primerange


def check_small(n,p):
    if p*p>=n:
        nodes=list(range(1,n))
    else:
        nodes=[]
        layer=0
        while len(nodes)<n-1:
            cap=(p-1)*p-1 if layer==0 else (p-1)**2*p**layer
            if p==3:
                cap=6 if layer==0 else 14*3**(layer-1)
            for u in range(1,2*cap+1):
                if u%p:
                    nodes.append(u*p**layer)
                    cap-=1
                    if not cap or len(nodes)==n-1:
                        break
            layer+=1
    assert 2*max(nodes)*p<=n*n,(n,p,max(nodes))
    assert len(set(nodes))==n-1
    assert loss(sorted(nodes),p)<=p-1


def check_large(n,p):
    m=51*n*n//(100*p)
    r=n-p-1
    h=2
    if min(m//2,p-1)<=r+h:
        return False
    return 2*min(m,p-1)-p+1>r+h+1


if __name__=='__main__':
    count=0
    for n in range(6,501):
        for p in primerange(3,n//2+1):
            check_small(n,p)
            count+=1
    print('small',count)
    for n in [3**j+k for j in range(4,9) for k in (-1,0,1)]+[3**j*3//2 for j in range(4,9)]:
        check_small(n,3)
    for n in (500,1000,2000,5000,10000):
        print(n,sum(not check_large(n,p) for p in primerange(51*n//100+1,n)))
