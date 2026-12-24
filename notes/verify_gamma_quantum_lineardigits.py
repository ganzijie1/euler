"""Linear digits indexed by order and a short range of h."""
from verify_gamma_quantum_shortpath import *
from verify_gamma_quantum_grid import down
from collections import defaultdict
from math import log,ceil

def shrink(i,r,parts):
    X,E=defaultdict(int),defaultdict(int)
    for s,v in parts:
        a,b,c=v.entries()
        E[s]+=a
        X[s]+=c-b
        X[s-1]-=b
    k=r-1
    while k<i-1:
        t=near(X[k],i+k+1)
        X[k]-=(i+k+1)*t
        X[k-1]+=t
        X[k+1]+=(k+1-i)*t
        E[k+1]-=t
        k+=1
        if k>=r+2 and abs(X[k])<=i:
            break
    assert k<=r+5+ceil(2*log(i)/log(log(i)))
    assert min(X)>=0
    return {u:col(E[u],0,X[u]) for u in set(X)|set(E)}

def certificate(path,N,K):
    root=path[N]
    H=path[K][2]
    y,m,den,cost=choose(root,H,N,K,'grid')
    if cost>den*100**2:
        print('endpoint bound exceeded',N,K,flush=True)
        return
    z=H.transpose()*m
    z=col(*(x*K**e for x,e in zip(z.entries(),[2,4,4])))
    carry=col(0,0,0)
    digits=defaultdict(list)
    for i in range(K-1,N-1,-1):
        r=path[i][1]
        if r==path[i+1][1]:
            t=col(*(near(x,den) for x in z.entries()))
            digits[i+1].append((r,t-carry))
            D=Mat(3,3,dn(i+1,r))
            z=D*z
            carry=D*t
        vals=sy(i,r)
        L,U=Mat(3,3,vals[:9]),Mat(3,3,vals[9:])
        det=abs(L.det())
        tmp=asint(L.inv()*det)*z
        t=col(*(near(x,den*det) for x in tmp.entries()))
        digits[i+1].append((r+1,L*t-carry))
        carry=U*t
        z=U*tmp
        den*=det
    digits[N].append((root[1],asint(root[2].inv()*y)-carry))
    total=col(0,0,0)
    R=root[2]
    largest=0
    for i in range(N,K+1):
        r=path[i][1]
        part=shrink(i,r,digits[i])
        size=max(abs(x) for v in part.values() for x in v.entries())
        assert size<=1000*i
        largest=max(largest,float(size)/i)
        highest=max(part)
        G=R
        for u in range(r,highest):
            G=asint(G*Mat(3,3,dn(i,u)).inv())
        for u in range(highest,min(part)-1,-1):
            if u in part:
                total+=G*part[u]
            if u>min(part):
                G=G*Mat(3,3,dn(i,u-1))
        P,d=path[i][-2:]
        R=div(R*P,d)
    assert total==y and total[1,0]==1
    print('passed',N,K,'largest ratio',largest,flush=True)
if __name__=='__main__':
    dn=lambdify((j,h),list(down(j,h)),modules='math')
    sy=blocks()[1]
    pairs=[tuple(map(int,a.split(','))) for a in argv[1:]] or [(12,500),(16,1500),(20,1500),(24,2400),(28,3600),(32,5500),(40,10000)]
    keep={x for pair in pairs for x in pair}
    path={r[0]:r if r[0] in keep else (r[0],r[1],None,None,None,None,*r[-2:]) for r in generate(max(keep),'critical')}
    for n,k in pairs:
        certificate(path,n,k)
