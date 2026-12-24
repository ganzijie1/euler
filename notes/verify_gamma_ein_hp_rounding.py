"""Finite differences and exact determinant of the integral solution lattice."""
from math import comb, factorial, isqrt, prod


def initial(n, k, u, v):
    b = [0]*(k+1)
    b[k-1:] = [u,v]
    for j in reversed(range(k-1)):
        b[j] = (n+j+2)*b[j+2]+j*b[j+1]
    a = [sum(comb(i,j)*b[j] for j in range(i+1)) for i in range(k+1)]
    assert all((n+i+2)*(a[i+2]-2*a[i+1]+a[i]) == a[i] for i in range(k-1))
    H = max(abs(a[0]),abs(a[1]))
    assert all(b[j]**2*n**j <= 4*H*H*n*4**j for j in range(k+1))
    return a[:2]


count = 0
for n in range(5,301):
    for k in range(2,isqrt(n)+1):
        x,y = initial(n,k,1,0)
        u,v = initial(n,k,0,1)
        assert abs(x*v-y*u)==prod(range(n+2,n+k+1))
        count += 1
print(count,"integral lattices")
q,s = [1,2],[0,1]
for n in range(1,501):
    for a in (q,s):
        a.append(2*(n+1)*a[n]-n*n*a[n-1])
        assert (n+1)*(a[n+1]-2*(n+1)*a[n]+(n+1)*n*a[n-1])==n*(n+1)*a[n-1]
    assert abs(q[n+1]*s[n]-q[n]*s[n+1])==factorial(n)**2
print("500 recurrence checks")
