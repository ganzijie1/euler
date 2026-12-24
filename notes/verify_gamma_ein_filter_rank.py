"""Check weighted observation determinants and the integer recurrence."""
from math import factorial
import sympy as sp


def run(b,k):
    d = 2*b-1
    a = b-1
    p = 1000003
    x,y = 2**b,2**a
    hlist = [[i for i in range(d)], [i*i for i in range(d)],
             [i*3+i//2 for i in range(d)]]
    start = 100
    rows = [list(map(int,sp.eye(d).row(i))) for i in range(d)]
    for l in range(d,b*(d-1)**2+1):
        m = start+l
        values = [0]*d
        for i in range(b):
            for t,c in ((i,k*i-(m-i)),(i+a,a*y),(i+b,b*x)):
                if t:
                    values = [(u+c*v)%p for u,v in zip(values,rows[l-t])]
        rows.append([(u*pow(m,-1,p))%p for u in values])
    for offsets in hlist:
        det = int(sp.Matrix([rows[b*i] for i in offsets]).det())%p
        assert det
    n = 80
    fact = [pow(factorial(i),-1,p) for i in range(n+1)]
    poly = [1]
    for _ in range(k):
        nxt = [0]*(len(poly)+b-1)
        for j,c in enumerate(poly):
            for i in range(b):
                nxt[j+i] = (nxt[j+i]+c)%p
        poly = nxt
    seq = [0]*(n+1)
    for u in range(n//a+1):
        for v in range((n-a*u)//b+1):
            m = a*u+b*v
            t = pow(2,m,p)*fact[u]*fact[v]%p
            for j,c in enumerate(poly[:n+1-m]):
                seq[m+j] = (seq[m+j]+t*c)%p
    for m in range(d,n+1):
        assert sum((m-i-k*i)*seq[m-i]-a*y*seq[m-i-a]-b*x*seq[m-i-b]
                   for i in range(b))%p==0
    print('passed',b,k)


if __name__=='__main__':
    for b in range(3,10):
        run(b,b+2)
