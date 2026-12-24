def valuation(x,p):
    if not x:
        return 10**9
    if p==2:
        return (x&-x).bit_length()-1
    j=0
    while x%p==0:
        j+=1
        x//=p
    return j

def step(m,p):
    a=0
    while p**(a+1)<=m:
        a+=1
    r=m
    v=0
    while r:
        r//=p
        v+=r
    mod=p**(v+a+1)
    rows=[[pow(j,k,mod) for k in range(1,m+1)] for j in range(1,m+1)]
    last=[0]*m
    v=0
    fact=1
    vals=[]
    for i in range(m):
        k=i+1
        e=valuation(k,p)
        v+=e
        fact*=k
        if v:
            low,j=min((valuation(x[i],p),j) for j,x in enumerate(rows))
            if low<v:
                pivot=rows[j]
                unit=p**low
                multiple=p**(v-low)
                inv=pow(pivot[i]//unit,-1,multiple)
                for l,x in enumerate(rows):
                    if j==l:
                        continue
                    h=(x[i]//unit*inv)%multiple
                    if h:
                        x[i:]=[(u-h*w)%mod for u,w in zip(x[i:],pivot[i:])]
                        last[l]=(last[l]-h*last[j])%mod
                pivot[i:]=[u*multiple%mod for u in pivot[i:]]
                last[j]=last[j]*multiple%mod
        scale=p**(a-e)*(-1)**i*pow(k*fact//p**(v+e),-1,p**(a+1))
        last=[(x+scale*(w[i]//p**v))%p**(a+1) for x,w in zip(last,rows)]
        vals.append(min(valuation(x,p) for x in last))
    return [a-j for j in vals]

def formula(m,p):
    r=1
    a=0
    while p*r<=m:
        r*=p
        a+=1
    return a-int(a>=2 and r+(p-1)*(r//p+2)<=m<2*r)

if __name__=="__main__":
    from itertools import groupby
    for p in (2,3,5,7,11):
        vals=step(200,p)
        print(p,[(j,len(list(y))) for j,y in groupby(vals)],flush=True)
        for m,v in enumerate(vals,1):
            assert v==formula(m,p),(p,m,v,formula(m,p))
