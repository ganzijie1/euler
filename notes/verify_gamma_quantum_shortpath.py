"""Exact bounded coefficients using integral quadratic transitions."""
from verify_gamma_quantum_path import *
from verify_gamma_quantum_syz import search

def blocks():
    out=[]
    for delta in range(2):
        L,U=search(2,delta)
        out.append(lambdify((j,h),[*L,*U],modules='math'))
    return out

def certificate(path,N,K,pol):
    root=path[N]
    H=path[K][2]
    y,m,den,cost=choose(root,H,N,K,2)
    if cost>den*100**2:
        print('endpoint bound exceeded',N,K,'log2 cost^2',cost.bit_length()-den.bit_length(),flush=True)
        return
    z=(H.transpose()*m)*K**4
    carry=col(0,0,0)
    digits={}
    for i in range(K-1,N-1,-1):
        _,r,_,_,_,_,P,d=path[i]
        vals=pol[path[i+1][1]-r](i,r)
        L,U=Mat(3,3,vals[:9]),Mat(3,3,vals[9:])
        assert P*L==U*d
        det=abs(L.det())
        tmp=asint(L.inv()*det)*z
        t=col(*(near(x,den*det) for x in tmp.entries()))
        digits[i+1]=L*t-carry
        carry=U*t
        z=P*z
        den*=d
    digits[N]=asint(root[2].inv()*y)-carry
    total=col(0,0,0)
    r=root[2]
    largest=0
    for i in range(N,K+1):
        size=max(abs(a) for a in digits[i].entries())
        assert size<=220*i**2
        largest=max(largest,float(size)/i**2)
        total+=r*digits[i]
        P,d=path[i][-2:]
        r=div(r*P,d)
    assert total==y and total[1,0]==1
    print('passed',N,K,'largest ratio',largest,flush=True)

if __name__=='__main__':
    pol=blocks()
    pairs=[tuple(map(int,a.split(','))) for a in argv[1:]] or [(12,500),(16,1500),(20,1000),(20,3000),(24,1600),(24,5000),(28,3000),(28,8000),(32,4600),(40,8000)]
    keep={x for pair in pairs for x in pair}
    path={r[0]:r if r[0] in keep else (r[0],r[1],None,None,None,None,*r[-2:]) for r in generate(max(keep),'critical')}
    for n,k in pairs:
        certificate(path,n,k,pol)
