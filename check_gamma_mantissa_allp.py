"""Exact cyclotomic trace in the quotient by 1+X+...+X^(q-1)."""
from math import comb, gcd
from check_gamma_mantissa_cyclotomic import multiply


def regularized_log(p,q,k):
    n = p**k
    inv = [(q-1-i)*pow(q,-1,n)%n for i in range(q-1)]
    v = [1]+[0]*(q-2)
    diff = [0]*q
    for j in range(1,p):
        diff[j%q] -= (-1)**j*comb(p,j)//p
    if p==2:
        diff[2%q] -= 1
    diff = [x-diff[-1] for x in diff[:-1]]
    for _ in range(p):
        diff = multiply(diff,inv,q,n)
    total = [0]*(q-1)
    for j in range(1,2*k+4):
        v = multiply(v,diff,q,n)
        h = 1
        while j%(h*p)==0:
            h *= p
        factor = (-p)**(j-1)//h*pow(j//h,-1,n)
        total = [(s+factor*y)%n for s,y in zip(total,v)]
    return total


def check(p,q,k):
    n = p**k
    coef = regularized_log(p,q,k)
    partial = [0]
    for i in range(1,n+1):
        partial.append((partial[-1]+(pow(i,-1,n) if i%p else 0))%n)
    count = 0
    for a in range(1,q):
        if gcd(a,q)>1:
            continue
        j = -a*n%q
        trace = q*(coef[0]-(coef[j] if j!=q-1 else 0))
        assert (trace+a*partial[n]-partial[a*n//q])%n==0,(p,q,k,a)
        count += 1
    return count


if __name__=='__main__':
    print(sum(check(p,q,k) for p in (2,3,5,7,11)
              for k in range(1,6) for q in range(2,20) if q%p))
