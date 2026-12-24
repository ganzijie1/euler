from math import gcd


def greedy(n, factor=2):
    remaining = {i: 4*i*(i+1)*(2*i+1) for i in range(n, factor*n)}
    known = remaining.pop(n)
    costs = []
    while remaining:
        remaining = {i: d//gcd(d, known) for i, d in remaining.items()
                     if known % d}
        if not remaining:
            break
        i = min(remaining, key=remaining.get)
        known = remaining.pop(i)
        costs.append((known, i))
    return costs


if __name__ == '__main__':
    for n in [32, 64, 128, 256, 512, 1024, 2048]:
        for factor in (2, 3):
            pairs = greedy(n, factor)
            print(n, factor, pairs[:3], max(pairs), round(sum(r for r,i in pairs)/n**2, 4), flush=True)
