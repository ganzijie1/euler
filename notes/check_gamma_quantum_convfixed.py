from flint import fmpq as Q
from math import factorial


def check(p,N):
    y=[Q(1,factorial(j)**2) for j in range(N+1)]
    f=[sum(y[i-p*j]*y[j]/(p**(2*j)) for j in range(i//p+1)) for i in range(N+1)]
    for i in range(2*p,N+1):
        assert i**3*f[i]==((2*i-1)*f[i-1]+(2*i-p)*f[i-p]
            +(f[i-p-1]-f[i-2])/(i-1)+(f[i-p-1]-f[i-2*p])/(i-p))
    print(p,N-2*p+1)


if __name__=='__main__':
    for p in (5,7,11,13,17):
        check(p,240)
