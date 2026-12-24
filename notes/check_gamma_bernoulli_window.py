from flint import fmpq as Q, arb, ctx
from math import lcm

def test(limit=512):
    ctx.prec = 6*limit
    root = arb(201).sqrt()
    for y,ex in [((15-root)/6,-9.57), ((15+root)/6,7.84)]:
        assert abs(y**4*(1-6*y+y**2)) < arb(ex).exp()
    D = 4
    stats = {}
    errors = 0
    for d in range(1,limit+1):
        p = lcm(D//4,d)*4//D
        D *= p
        if d < 8 or p == 1:
            continue
        h = d.bit_length()-1
        n = 1<<h
        s = d//3
        a,b = 0,0
        for j in range(1,s+1):
            C = D*Q.bernoulli(2*j)/(2*j)
            assert C.denominator == 1
            t = int(C.numerator)
            a = (a<<(2*h))+t
            b = (b<<(2*h))+t*((1<<(2*j))-1)
        def main_term(v):
            return D*(sum(Q(1,k) for k in range(1,v+1))-Q(1,2*v))
        u,v = main_term(n), main_term(n//2)
        for z in (-1,0,1):
            I = (1-h+z)*u+(h-z)*v
            assert I.denominator==1 and I.numerator%p==0
            A = a+(h-z)*b
            J = (A+(1<<(2*h*s-1)))>>(2*h*s)
            exact = D*(arb.const_euler()+z*arb(2).log())
            err = abs(arb(I+Q(A,1<<(2*h*s)))-exact)
            if d >= 32:
                assert err < (-arb(d)/10).exp()
            if not abs(arb(I+J)-exact)<arb(1)/2:
                errors += 1
            stats.setdefault(z,[]).append((d,J%p))
    for z,S in stats.items():
        print(z,len(S),"tests, divisible at",[d for d,r in S if r==0])
    print("rounded differently from real constant:",errors)

if __name__ == "__main__":
    test()
