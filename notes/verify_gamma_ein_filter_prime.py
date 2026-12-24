"""Compare the filtered modular recurrence with direct convolution and fractions."""
from math import isqrt
from verify_gamma_ein_filter import block


def check(b):
    a,x,y = b-1,2**b,2**(b-1)
    k = 2*((b*x+a*y)//(2*b*b))
    start = b*x+a*y+a*k//2
    end = start + b*isqrt(b)
    roots = block(b,k)
    poly = [1]
    for _ in range(k):
        nxt = [0]*(len(poly)+a)
        for i,c in enumerate(poly):
            for j in range(b):
                nxt[i+j] += c
        poly = nxt
    count = hits = primes = 0
    for p in range(end//(2*a)+1, (b*x+a*y)*9//(10*b)):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        primes += 1
        assert end<2*a*p
        h = [0]*(end-a*p)
        h[0] = pow(2,a*k,p)
        direct = [0]*len(h)
        factors = [1]
        for i in range(1,p):
            factors.append(factors[-1]*pow(i,-1,p)%p)
        for u in range((len(h)-1)//a+1):
            for v in range((len(h)-1-a*u)//b+1):
                t = a*u+b*v
                weight = factors[u]*factors[v]*pow(2,t+a*k,p)%p
                for j,c in enumerate(poly[:len(h)-t]):
                    direct[t+j] = (direct[t+j]+weight*c)%p
        for i in range(len(h)):
            if i%p==0:
                h[i] = direct[i]
            else:
                # Multiples of p need initial data from convolution.
                def get(j):
                    return h[j] if j>=0 else 0
                def term(j):
                    return j*get(j)-a*y*get(j-a)-b*x*get(j-b)
                rhs = (term(i-1)+term(i-b)-term(i-b-1)+a*y*get(i-a)+b*x*get(i-b)
                       +k*(get(i-1)-get(i-b-1))-b*k*(get(i-b)-get(i-b-1)))
                h[i] = rhs*pow(i,-1,p)%p
        assert h == direct
        for j in range(end-start):
            t = start+j-a*p
            v = (b*pow(2,a*p,p)*h[t]-a*pow(2,b*p,p)*h[t-p])%p
            count += 1
            if v:
                hits += 1
                if j<b:
                    assert roots[j].denominator%p==0
    print(b,primes,count,hits)


if __name__=='__main__':
    for b in (6,7,8):
        check(b)
