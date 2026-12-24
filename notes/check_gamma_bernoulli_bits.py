from math import lcm
from flint import arb, ctx, fmpq as Q


def run(limit=1024):
    ctx.prec = 6*limit
    D = 4
    zero, half, total = [], [], 0
    for d in range(1, limit+1):
        prev = D
        D = 4*lcm(D//4,d)
        if d < 32 or D == prev:
            continue
        total += 1
        h = d.bit_length()-1
        n, s = 1<<h, d//3
        A = 0
        terms = {}
        for j in range(1,s+1):
            t = D*Q.bernoulli(2*j)/(2*j)
            assert t.denominator == 1
            c = int(t.numerator)*(1+h*((1<<(2*j))-1))
            A = (A<<(2*h))+c
            if j >= (d+3)//4:
                terms[j] = c<<(2*h*(s-j))
        shift = 2*h*s-h
        K = (A+(1<<(shift-1)))>>shift
        if d >= 128:
            def val(x):
                return (x & -x).bit_length()-1
            M = lcm(*range(1,d//40+1))
            M >>= val(M)
            target = ((1<<val(terms[min(terms)]))//3)<<val(terms[s])
            delta = 0
            for j in range(s,min(terms),-1):
                g = val(terms[j])
                assert g == 2*h*(s-j)+h-val(j)+val(h-1)
                modulus = 1<<(val(terms[j-1])-g)
                odd = M*(terms[j]>>g)
                u = (((target-delta)>>g)*pow(odd,-1,modulus))%modulus
                delta += u*M*terms[j]
            assert (delta-target)%(1<<val(terms[min(terms)])) == 0
            assert delta%M == 0
            if (A+delta+(1<<(shift-1)))>>shift != K:
                print("rounding changed", d, float(Q(delta,1<<shift)))
                assert abs(2*((A%(1<<shift))-(1<<(shift-1))))<=2*abs(delta)
        def f(v):
            return sum(Q(1,k) for k in range(1,v+1))-Q(1,2*v)
        I = D*((1-h)*f(n)+h*f(n//2))
        assert I.denominator == 1
        assert abs(arb(I+Q(A,1<<(shift+h)))-D*arb.const_euler()) < (-arb(d)/5).exp()
        assert abs(arb(n*I+K)-n*D*arb.const_euler()) < Q(1,2)
        if K%n == 0:
            zero.append(d)
        if K%n == n//2:
            half.append(d)
    print(total,zero,half)


if __name__ == '__main__':
    run()
