from flint import fmpq as Q, arb, ctx


def verify(limit):
    ctx.prec=4*limit+100
    pairs=set()
    for b in range(2,limit+1):
        j=1
        while b**(j+1)<=limit:
            h=1
            while b**(j+h)<=limit:
                pairs.add((b**j,b**(j+h),j,h))
                h+=1
            j+=1
    nodes={x for m,n,j,h in pairs for x in (m,n)}
    inv=[Q(1)]
    for i in range(1,limit+1):
        inv.append(-sum(inv[i-t]/(t+1) for t in range(1,i+1)))
    errors={}
    for m in range(1,limit+1):
        if m in nodes:
            total=Q(0)
            target=arb.const_euler()+arb(m).log()
            for i in range(1,limit+1):
                total-=inv[i]/i
                if i>=m:
                    errors[m,i]=target-total
        inv=[Q(1)]+[inv[i]-inv[i-1] for i in range(1,limit+1)]
    count=0
    for m,n,j,h in sorted(pairs):
        prev=None
        for N in range(n,limit+1):
            ratio=errors[n,N]/errors[m,N]
            assert prev is None or ratio<prev
            sign=(-1)**(m-1+int(N<m+n-2))
            assert sign*((j+h)*errors[m,N]-j*errors[n,N])>0
            prev=ratio
            count+=1
    print(limit,len(pairs),count)


if __name__=='__main__':
    verify(256)
