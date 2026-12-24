from math import gcd
def v(x,p,h):
    if x==0: return h
    t=0
    while x%p==0:
        t+=1
        x//=p
    return t
def local(p,m):
    h=1
    while p**(h+1)<=m:h+=1
    mod=p**h
    coeff=[]
    for i in range(1,m+1):
        e=v(i,p,h)
        coeff.append(mod//p**e*pow(i//p**e,-1,mod)%mod)
    rows=[coeff[j::-1]+[0]*(m-1-j) for j in range(p-1,m)]
    for i in range(p,(m-1)//p+1,p):
        row=[0]*m
        row[i*p]=mod//p**v(i,p,h) if i*p<m else 0
        row[i]=-row[i*p]
        rows.append(row)
    for j in range(m-1,0,-1):
        if not rows:break
        i=min(range(len(rows)),key=lambda i:v(rows[i][j],p,h))
        d=v(rows[i][j],p,h)
        if d==h:continue
        a=rows.pop(i)
        inv=pow(a[j]//p**d,-1,mod)
        for r in rows:
            u=r[j]//p**d*inv%mod
            if u:r[:j]=[(x-u*y)%mod for x,y in zip(r[:j],a[:j])]
        if d:rows.append([x*(mod//p**d)%mod for x in a])
    return max([h-v(r[0],p,h) for r in rows]+[0])
if __name__=='__main__':
    for p in [2,3,5,7]:
        last=0
        for m in range(1,96):
            k=local(p,m)
            want=int(m>=p)
            while want and (2*p-1)*p**want<=m:
                want+=1
            assert k==want,(p,m,k,want)
            if k>last: print(p,m,k,'smith',k*p**k-(k-1)*p**(k-1),flush=True)
            last=k
        for k in range(2,9):
            m=(2*p-1)*p**(k-1)
            if m>450:break
            assert local(p,m-1)==k-1 and local(p,m)==k
    print('thresholds verified')
