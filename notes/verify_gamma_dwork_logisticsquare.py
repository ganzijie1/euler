from math import comb
from sympy import primepi
from flint import nmod_mat
def test(n):
    l=n+1
    b=l*l
    def diff(k,j,d):
        v=[0]*b
        for i in range(d+1):
            t=(-1)**(d-i)*comb(d,i)
            v[k*(i+j)-1]+=t
            v[i+j-1]-=t
        return v
    rows=[diff(k,j,l) for k in range(2,l+1) for j in range(1,b//k-n)]
    a=[k**n-1 for k in range(l+1)]
    for k in range(3,l+1):
        r=a[k]
        u=diff(k,1,n)
        for j in range(k-1,2,-1):
            q,r=divmod(r,a[j])
            u=[v-q*w for v,w in zip(u,diff(j,1,n))]
        u=[a[2]*v-r*w for v,w in zip(u,diff(2,1,n))]
        assert sum(i**n*v for i,v in enumerate(u,1))==0
        rows.append(u)
    return b-l-int(primepi(b))-nmod_mat(rows,1000003).rank()
if __name__=='__main__':
    print([(n,test(n)) for n in range(4,24)])
