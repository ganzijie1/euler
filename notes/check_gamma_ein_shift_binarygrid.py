from flint import fmpz_mat
from math import gcd,factorial,log

def predicted(m):
    prod=[1]
    for j in range(1,m+1):
        prod.append(prod[-1]*(2**j-1))
    ans=0
    for i in range(m+1):
        f=factorial(i)
        f//=f&-f
        ans=gcd(ans,(f//gcd(f,prod[m-i]))*(prod[m]//prod[i]))
    return ans

def check(m):
    rows=[[2**(j*k) for k in range(m+1)] for j in range(1,m+2)]
    for k in range(1,m+1):
        rows.append([0]*k+[factorial(k)]+[0]*(m-k))
    h=fmpz_mat([v[::-1] for v in rows]).hnf()
    assert h[m,m]==predicted(m),(m,h[m,m])

if __name__=="__main__":
    for m in range(1,29):
        check(m)
    for m in [10,20,40,80,160,320]:
        b=predicted(m)
        print(m,b.bit_length(),log(b)/log(factorial(m)))
