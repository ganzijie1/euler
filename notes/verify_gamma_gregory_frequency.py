"""Check the two families with exact rationals. No numerical gamma input."""
from math import isqrt, log
from flint import fmpq as Q


def optimum(b,t):
    u,v=int(b.p),int(b.q)
    prev,curr=1,0
    best=None
    while v:
        digit,rem=divmod(u,v)
        prev,curr=curr,digit*curr+prev
        u,v=v,rem
        loss=curr*t+Q(v,b.q)
        if best is None or (loss,curr)<best:
            best=loss,curr
        if curr*t>best[0]:
            break
    return best


def check(n):
    j=(n+15)//16
    k0=isqrt((n-1)//4)+1
    k1=isqrt(n//2)-1
    rows=[{4*j:1,4*j+4:-1,5*j:-1,5*j+5:1}]
    rows.extend({k*k:1,k*(k+1):-2,(k+1)**2:1} for k in range(k0,k1+1))
    left=(n+3)//4
    a=(left-1).bit_length()
    indices=set().union(*rows,{left,2*left,2**a})
    assert min(indices)*4>=n and max(indices)*4<=3*n
    h=[Q(1)]
    for i in range(1,n+1):
        h.append(-sum(h[i-t]/(t+1) for t in range(1,i+1)))
    values={}
    for m in range(1,max(indices)+1):
        if m in indices:
            values[m]=-sum(h[i]/i for i in range(1,n+1))
        h=[h[0]]+[h[i]-h[i-1] for i in range(1,n+1)]
    logs=[]
    for i,row in enumerate(rows):
        assert sum(row.values())==0
        product=Q(1)
        for m,w in row.items():
            product*=Q(m)**w
        assert product==1
        value=abs(sum(values[m]*w for m,w in row.items()))
        assert value>0
        if i==0:
            t=a*value
        logs.append(log(int(value.p))-log(int(value.q)))
    b=values[2**a]-a*(values[2*left]-values[left])
    loss,x=optimum(b,t)
    assert loss==x*t+abs(x*b-(x*b+Q(1,2)).floor())
    entropy=log(4)-0.75*log(3)
    print(n,len(rows),round(logs[0]+entropy*n+1.5*log(n),4),
          round(logs[-1]+log(2)*n+1.5*log(n),4),
          round(max(abs(a-b) for a,b in zip(logs,logs[1:]))/n**0.5,4),x,flush=True)


if __name__=='__main__':
    for den in range(2,35):
        for num in range(1,den):
            for t in [Q(1,23),Q(1,500),Q(1,10**5)]:
                b=Q(num,den)
                assert optimum(b,t)==min((x*t+abs(x*b-(x*b+Q(1,2)).floor()),x)
                                         for x in range(1,den+1))
    for n in [128,193,256,361,512]:
        check(n)
