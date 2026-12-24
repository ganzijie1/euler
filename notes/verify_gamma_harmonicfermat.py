from verify_gamma_harmonicfirst import run
from math import isqrt
from sympy import nextprime


def test(M):
    p=int(nextprime(isqrt(M)))
    w=run(M,1,1)
    mod=p**(p+1)
    vals=[0]
    h=0
    for j in range(1,16*M+1):
        for a in range((j-1)*p+1,j*p):
            h=(h+pow(a,-1,mod))%mod
        vals.append(h)
    def L(b):
        return sum(c*vals[b*j] for j,c in enumerate(w))%mod
    for b in (2,3,4):
        assert (L(b)-pow(b,p-1,mod)*L(1))%mod==0
        q=(pow(b,p-1,p*p)-1)//p
        assert (L(1)-2*L(b)+L(b*b)+p**p*q*q)%mod==0
    print(M,p,'ok',flush=True)


if __name__=='__main__':
    for M in [16,24,26,48,50,120,122,168,170,288,290,360]:
        test(M)
