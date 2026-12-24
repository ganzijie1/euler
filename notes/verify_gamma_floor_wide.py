"""Interval checks for the prefix and the intermediate denominator range."""
from flint import arb, ctx, fmpz
from verify_gamma_million import reduce_pair

ctx.prec = 800200
s = fmpz(1)<<800000
h = (arb.const_euler()*s).floor().unique_fmpz()
assert h is not None
# The interval for B_n gamma has left endpoint x/s modulo 1 and width b/s.
x = b = fmpz(0)
for n in range(1,48001):
    b = n*(b+1)
    x = (n*(x+h))%s
    assert b*2**50 < s
    if n<=60:
        assert arb(min(x,s-x-b))/s > (-arb(n)).exp()
    else:
        assert min(x,s-x-b) > s>>45
print('prefix passed',n,b.bit_length(),flush=True)

ctx.prec=76000
s = fmpz(1)<<75000
h = (arb.const_euler()*s).floor().unique_fmpz()
matrix = reduce_pair(s,h,33000)
for a,b in (matrix[:2],matrix[2:]):
    q = abs(b)
    p = -a if b>0 else a
    assert 2**32000 < q < 2**34000
    assert q.gcd(p)==1
    assert q*max(abs(q*h-p*s),abs(q*(h+1)-p*s))<s
    print('intermediate certificate',q.bit_length(),int(q%1000000007))

ctx.prec = 160
D = 2400
log_bound = arb(D).lgamma()+arb(D).log()+ (D*D//2)*arb(D+1).log()
assert D*arb(2).log()+(D*D//4)*arb(D+2).log() < 11500000
assert 1200*arb(40006000).log() < 21500
assert arb(2).log()*32000>22000
assert arb(2).log()*34000<24000
assert arb(4).log()+log_bound+D*arb(40006000).log()-40000000 < -11515000
print('large range',log_bound.str(14))
