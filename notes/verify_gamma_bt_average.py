from fractions import Fraction as F
from random import Random
from math import lcm, log
from verify_gamma_dickmanrecipbinet import h, value


def evaluate(nodes, data, level):
    product = [1]
    for i in nodes:
        product = [a-i*i*b for a, b in zip(product+[0], [0]+product)]
    coefficients = [F(0)]*len(nodes)
    for i in nodes:
        c = data[i]
        for j in nodes:
            if i != j:
                c *= F(i*i, i*i-j*j)
        v = 0
        for k in range(len(nodes)):
            v = product[k]+i*i*v
            coefficients[k] += c*v
    return value(coefficients, level)


def check(n):
    size = 4*n
    data = {i: h(2*i)-h(i) for i in range(1, size+1)}
    q = lcm(*(4**k-1 for k in range(1, n)))
    parts = {}
    for p in range(2, q+1):
        if q == 1:
            break
        power = 1
        while q % p == 0:
            power *= p
            q //= p
        if p > 2*size and power > 1:
            parts[power] = 0
    total = 0
    sum_log = 0
    rng = Random(20261221)
    assert parts
    for _ in range(1000):
        nodes = rng.sample(range(1, size+1), n)
        denominator = evaluate(nodes, data, size.bit_length()).denominator
        total += 1
        sum_log += log(denominator)
        for power in parts:
            parts[power] += int(denominator % power == 0)
    print(n, total, parts, sum_log/total/n**2, flush=True)


if __name__ == "__main__":
    for n in (8, 9, 12):
        check(n)
