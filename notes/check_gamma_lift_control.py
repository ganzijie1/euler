"""Exact moment tests with integer dilation and exponential correction."""
from math import comb, factorial

def check(m,b):
    c = {1:1}
    for i in range(1,m+1):
        w = (-1)**(i-1)*comb(m,i)
        c[b*i] = c.get(b*i,0)-2*w
        for j in range(1,m+1):
            a = b*b*i*j
            c[a] = c.get(a,0)+w*(-1)**(j-1)*comb(m,j)
    assert sum(c.values())==0
    for k in range(1,m):
        assert sum(v*a**k for a,v in c.items())==1

    def moment(k,p):
        corr = (-1)**(m-1)*k*comb(k,m)*pow(b,k,p)
        return (corr+sum(v*pow(a,k,p) for a,v in c.items()))%p

    count = 0
    for p in [3,5,7,11,13,17,19,23,29,31,37,41,43]:
        if p<=max(m,b):
            continue
        assert moment(p-1,p)==1
        for r in range(1,4):
            assert moment(p**r,p)==1
            k = p**r*(p-1)
            assert moment(k,p**r)==0
        count += 1
    return count

if __name__ == "__main__":
    print(sum(check(m,b) for m in range(2,11) for b in [2,3,5]))
