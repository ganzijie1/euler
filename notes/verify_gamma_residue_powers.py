"""Exact residue interpolation for powers and integral coefficients."""
from fractions import Fraction as Q
from math import comb, prod

def choose(x,k):
    v=Q(1)
    for j in range(k):
        v=v*(x-j)/(j+1)
    return v

def check(d):
    m=d+1
    n=2*m
    B=2**(2*n+1)
    H=[Q(0)]
    for i in range(1,6*m+3):
        H.append(H[-1]+Q(1,i))
    def g(i):
        return H[2*i]-H[i]+Q(1,4*i)
    vals=[sum((-1)**(m-k)*comb(m,k)*(a+k)**d*g(a+k) for k in range(m+1))
          for a in range(1,n+2)]
    ts=[]
    for s in range(m):
        r=2*(m-1-s)+1
        x=-Q(r,2)
        weights=[-2**d*B*comb(n,r)*(2*a)*comb(2*a+n,n)*choose(x-1,a-1)*choose(n+1-x,n+1-a)
                 for a in range(1,n+2)]
        assert all(w.denominator==1 for w in weights)
        ts.append(sum(w*y for w,y in zip(weights,vals)))
        assert sum(comb(m+v-1,v)*ts[s-v] for v in range(s+1))==B*(2*s+1)**d

if __name__=='__main__':
    for d in range(2,25):
        check(d)
    print('all 322 powers verified exactly, d=2..24')
