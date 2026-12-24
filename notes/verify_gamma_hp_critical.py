"""A rational lower bound for the limiting Schur complement."""
from fractions import Fraction as Q
v = [970,-337,417,27,138,87,86,76,69,63,58,54,51,48,45,42,40,39,37,44]
x = {i:Q(t,1000) for i,t in enumerate(v,1)}
H = Q(0)
ans = -Q(984,1000)
for i in range(1,201):
    H += Q(1,i)
    u = x.get(i,Q(0))
    w = sum(t/(i-j) for j,t in x.items() if j!=i)
    ans += 2*u/i-(H-Q(981,1000))*u*u-w*w/(H-Q(984,1000))
ans -= sum(abs(t) for t in x.values())**2/180
print(float(ans))
assert ans>Q(3,100)
