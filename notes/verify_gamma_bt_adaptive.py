from fractions import Fraction as F
from math import gcd, lcm, log
from verify_gamma_bt_average import evaluate
from verify_gamma_dickmanrecipbinet import h


def dot(u, v):
    return u[0]*v[0]+u[1]*v[1]


def shortest(u, v):
    while True:
        if dot(u, u) > dot(v, v):
            u, v = v, u
        k = round(F(dot(u, v), dot(u, u)))
        if not k:
            return u, v
        v = (v[0]-k*u[0], v[1]-k*u[1])


def image(values):
    common = lcm(*(x.denominator for x in values))
    nums = [int(common*x) for x in values]
    delta = gcd(*(z-nums[0] for z in nums[1:]))
    g = gcd(common, delta)
    step = g//gcd(g, nums[0])
    period = delta//g
    residue = (step*nums[0]//g*pow(common//g, -1, period)) % period
    u, v = shortest((step, residue), (0, period))
    assert abs(u[0]*v[1]-v[0]*u[1]) == step*period
    for b, a in (u, v):
        assert (common*a-b*nums[0]) % delta == 0
    return u, v, step*period


def sample(n, anchors):
    data = {i: h(2*i)-h(i) for i in range(1, 4*n+1)}
    values = [evaluate(anchors+[i], data, (4*n).bit_length())
              for i in data if i not in anchors]
    u, v, index = image(values)
    print(n, round(log(index)/n**2, 5),
          round(log(dot(u, u))/(2*n**2), 5),
          round(log(dot(v, v))/(2*n**2), 5), flush=True)


if __name__ == "__main__":
    for n in [4, 8, 12, 16, 24, 32, 48, 64]:
        sample(n, list(range(1, n)))
