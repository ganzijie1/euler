"""An explicit signed rational direction from doubling log arguments."""
from math import comb, lcm
from notes.gamma_sondow_cone import prime


def mul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def check(n):
    d = lcm(*range(1,n+1))
    H = [0]
    for i in range(1,n+1):
        H.append(H[-1]+d//i)
    B = [comb(n,i)**2 for i in range(n+1)]
    P = []
    value = 0
    for i in range(n):
        value += 2*B[i]*(H[n-i]-H[i])
        P.append(value)
    neg = [v*(-1)**i for i,v in enumerate(P)]
    Q = mul(P,neg)[::2]
    P2 = [0]*(2*n-1)
    P2[::2] = P
    a = mul([-1,1],Q)
    b = mul([1,0,-1],mul(neg,P2))
    D = lcm(*range(1,14*n+1))
    K = [0]
    for i in range(1,14*n+1):
        K.append(K[-1]+D//i)
    A = [sum(x*K[n+h+i] for i,x in enumerate(B)) for h in range(12*n+1)]
    nonzero = 0
    for m in range(n+1,5*n+1):
        c = a+[0]*(m-len(a))+b
        assert sum(c)==0
        log = [0]*m+mul(c,P)
        for p in range(2,len(log)):
            if prime(p):
                power = p
                total = 0
                while power < len(log):
                    total += sum(log[power::power])
                    power *= p
                assert total == 0
        nonzero += bool(sum(v*A[m-n-1+i] for i,v in enumerate(c)))
    assert nonzero
    return nonzero


if __name__ == '__main__':
    print(sum(check(n) for n in range(1,31)))
