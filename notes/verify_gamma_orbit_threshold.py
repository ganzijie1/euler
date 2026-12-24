from sympy import primerange


def valuation(n,p):
    count=0
    while n%p==0:
        count+=1
        n//=p
    return count


def loss(nodes,p):
    count = {}
    for i in nodes:
        r = p
        while r<=nodes[-1]:
            key = r,i%r
            count[key] = count.get(key,0)+1
            r *= p
    worst = 0
    for i in nodes:
        cost = -(len(nodes)-1)*valuation(i,p)
        r = p
        while r<=nodes[-1]:
            cost += count[r,i%r]-1
            r *= p
        worst = max(worst,cost)
    return worst


def check(n,p):
    q = 1
    bound=n-1
    k = 0
    while q*p<n:
        q*=p
        k+=1
        bound=max(bound,q*(n-q))
    h=n//q+1
    assert h*bound<=n*n
    if h>=p:
        return 0
    if k==1:
        nodes=list(range(1,n))
    else:
        nodes=[]
        for l in range(k):
            cap=h*p-1 if l==0 else h*(p-1)*p**l
            i=1
            while len(nodes)<n-1 and cap:
                if i%p:
                    nodes.append(i*p**l)
                    cap-=1
                i+=1
    assert len(set(nodes))==n-1 and max(nodes)*p<=n*n
    assert loss(sorted(nodes),p)<=h
    return 1


if __name__=='__main__':
    tested=interpolated=0
    for n in range(3,401):
        for p in primerange(2,n):
            interpolated+=check(n,p)
            tested+=1
    print(tested,interpolated)
