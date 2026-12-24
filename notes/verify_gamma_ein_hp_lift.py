"""Common roots modulo p, followed by the first lift for each hit."""
from sympy import primerange


def pair(n):
    if not n:
        return 1,0
    prev_q,q,prev_k,k=1,2,0,3
    for j in range(1,n):
        f=2*(j+1)*q-j*j*prev_q
        assert (f-1)%(j+1)==0
        g=2*(j+1)*k-j*j*prev_k+2*((f-1)//(j+1))-2*j*prev_q+1
        prev_q,q,prev_k,k=q,f,k,g
    return q,k


hits=[]
for p in primerange(3,3500):
    a,b=1,2
    u,v=0,1
    for n in range(1,p):
        if not b and not v:
            hits.append((p,n))
        if n+1==p:
            break
        a,b=b,(2*(n+1)*b-n*n*a)%p
        u,v=v,(2*(n+1)*v-n*n*u+2*pow(n+1,-1,p)-1)%p
print(hits)
for p,r in hits:
    v0,w0=pair(r)
    v1,w1=pair(r+p)
    assert v0%p==w0%p==v1%p==w1%p==0
    c=(v1-v0)//p%p
    a=-(v0//p)*pow(c,-1,p)%p
    v,w=pair(r+p*a)
    print(p,r,v0//p%p,c,a,v%(p*p),w%(p*p))
    assert v%(p*p)==0 and w%(p*p)!=0
for p in primerange(5,32):
    for r in range(p):
        q,k=pair(r)
        q1,k1=pair(r+p)
        for a in (2,p,p+1):
            Q,K=pair(r+a*p)
            assert (Q-q-a*(q1-q)+p*a*(a-1)*q)%(p*p)==0
            if a==p:
                assert (K-k+2*p*q)%(p*p)==0
