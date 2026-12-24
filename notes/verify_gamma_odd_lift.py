from math import comb
from collections import defaultdict
from sympy import factorint

def weights(c):
    return {i:(2*i-1)*c.get(i,0)-(2*i+1)*c.get(i+1,0) for i in range(1,max(c)+1)}

def logs(c):
    h=defaultdict(int)
    for i,w in weights(c).items():
        if w:
            for p,e in factorint(4*i).items():
                h[p]+=int(e)*w
    return {p:a for p,a in h.items() if a}

def lift(m,S,A):
    c=defaultdict(int)
    c[1]=S
    for j in range(m):
        t=A*(2*j+1)*comb(2*j,j)
        assert t%(2*4**j)==0
        t=t//(2*4**j)-S
        for k in range(j+1):
            c[k+2]+=(-1)**k*comb(j,k)*t
    for p,h in logs(c).items():
        for i in range(1,m+3):
            b=h*(-1)**i*comb(m+2,i)
            for n in range(i+1,p*i+1):
                c[n]+=4*(2*n-1)*b
                c[2*n]-=(4*n-3)*b
                c[2*n-1]-=(4*n-1)*b
    w=weights(c)
    assert sum(w.values())==S and 2*sum(c.values())==A
    assert not logs(c)
    assert all(sum(x*i**j for i,x in w.items())==0 for j in range(1,m))
    return c

if __name__=='__main__':
    for m in range(2,33):
        q=2**(2*m-1-(m-1).bit_count())
        for S,A in [(1,0),(0,q),(3*q+1,2*q)]:
            c=lift(m,S,A)
        print(m,max(c),max(map(abs,c.values())).bit_length())
