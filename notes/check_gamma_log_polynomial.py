from flint import ctx,arb

def bound(a,b,cap):
    pending=[(a,b)]
    count=0
    while pending:
        left,right=pending.pop()
        mid=(left+right)//2
        x=arb(mid,right-mid)/(10**15)
        y=x*x
        z=abs(x**30*(1-6*x+y)**6*(1-5*x+y)**3*(1-9*x+7*y-x*y))
        if z<cap:
            count+=1
        else:
            assert right-left>1
            pending.extend([(left,mid),(mid,right)])
    return count

if __name__=='__main__':
    ctx.prec=100
    print(bound(0,171573*10**9,arb("-74.72").exp()))
    print(bound(171572*10**9,5828428*10**9,arb("59.61").exp()))
