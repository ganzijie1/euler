"""Exact checks of the two adjoint identities, including the boundary k=0,1."""
from math import factorial

def verify(limit):
    der = [1]
    for k in range(1, limit+1):
        der.append(k*der[-1]+(-1)**k)
    c = [factorial(k)*v for k,v in enumerate(der)]
    b = [v*v for v in der]
    def adjoint(values, k):
        if k < 2:
            return -values[k]
        return -values[k]+k*(k-1)*(values[k-1]+(k-1)*values[k-2])
    for k in range(limit+1):
        assert adjoint(c,k) == -int(k == 0)
        assert adjoint(b,k) == k-1
    print(limit+1, 'basis elements verified for C and B')

if __name__ == '__main__':
    verify(1000)
