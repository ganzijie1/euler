from math import isqrt, comb, prod
from verify_gamma_bt_half import cardinal
from verify_gamma_bt_round import vector


def rows(n,m):
    endpoint = 2**m.bit_length()
    result = {}
    for j in range(1,n-1):
        if j>n//2:
            result[j]=vector(n,j,endpoint,m)
        else:
            def f(i):
                return (i*i-endpoint**2)*cardinal(n//2,j,i)
            result[j]=[(-1)**(i-1)*comb(2*m,m-i)*int(4**n*f(i)-f(2*i))
                       for i in range(1,m+1)]
    return result


def check(n,m):
    data = rows(n,m)
    primes = [p for p in range(m+(m+1)//2+1,2*n-2)
              if all(p%i for i in range(2,isqrt(p)+1))]
    for p in primes:
        for j in range(1,p-m):
            c = list(data[j])
            for i in range(p-m,(p+1)//2):
                pivot = data[i][i-1]
                a = -c[i-1]*pow(pivot,-1,p)%p
                c = [(x+a*y)%p for x,y in zip(c,data[i])]
            assert not any(c),(n,m,p,j)
    print(n,m,len(primes),prod(primes),flush=True)


if __name__=='__main__':
    for n in (24,40,64,80,100):
        for m in (n+1,n+4):
            check(n,m)
