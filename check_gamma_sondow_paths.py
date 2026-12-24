from fractions import Fraction
from collections import defaultdict
from itertools import combinations, product
from math import lcm, comb
from check_gamma_sondow_minors import row


def check_paths(n):
    ways = {2*n+3: Fraction(1)}
    for h in range(2*n,0,-1):
        layer = defaultdict(Fraction)
        for x,b in ways.items():
            if h%2 == 0 and x%2 == 0:
                b *= Fraction(h,h+2)
            layer[x] += b
            layer[x+1] += b
        ways = layer
    weights = row(n)
    den = lcm(*range(1,n+1))
    for j in range(n,2*n+2):
        assert ways.get(2*j+2,0)*den == weights[j]
    assert sum(weights) == den*comb(2*n,n)


def insert(paths, z, steps):
    left = [path for path in paths if path[0] < z]
    extra = [z-h for h in range(steps+1)]
    if left:
        extra = [max(x,y+1) for x,y in zip(extra,left[-1])]
    new = left+[extra]
    for i, path in enumerate(paths[len(left):],1):
        hit = next((h for h,x in enumerate(path) if x == new[-1][h]),None)
        if hit is not None:
            assert 1 <= hit <= steps and i <= steps
            assert path[hit] <= z+i-1
            path = path[:hit]+[x+1 for x in path[hit:]]
        new.append(path)
    assert all(x-y in (0,1) for path in new for x,y in zip(path,path[1:]))
    assert all(x<y for a,b in zip(new,new[1:]) for x,y in zip(a,b))


def exhaust(r, steps):
    options = []
    for start in range(0,2*r,2):
        paths = []
        for bits in product([0,1],repeat=steps):
            path = [start]
            for bit in bits:
                path.append(path[-1]-bit)
            paths.append(path)
        options.append(paths)
    checks = 0
    for subset in combinations(range(r),r-1):
        z = 2*next(i for i in range(r) if i not in subset)
        for paths in product(*(options[i] for i in subset)):
            if all(x<y for a,b in zip(paths,paths[1:]) for x,y in zip(a,b)):
                insert(paths,z,steps)
                checks += 1
    return checks


def check_top(r):
    count = 0
    for missing in range(r):
        def propagate(i, paths):
            nonlocal count
            if i < r:
                if i == missing:
                    propagate(i+1, paths)
                    return
                for steps in product([0,1],repeat=2*i):
                    line = [2*i+3]
                    for step in steps:
                        line.append(line[-1]+step)
                    if paths and any(x >= y for x,y in zip(paths[-1],reversed(line))):
                        continue
                    propagate(i+1,paths+[line[::-1]])
                return
            ghost = [2*missing+3]*(2*missing+1)
            if missing:
                for t,x in enumerate(paths[missing-1]):
                    ghost[t] = max(x+1,ghost[t])
            updated = paths[:missing]+[ghost]
            last = 2*missing+1
            for line in paths[missing:]:
                hit = max((t for t,x in enumerate(updated[-1]) if x == line[t]),default=-1)
                assert hit <= last
                last = hit
                updated.append([x+(t <= hit) for t,x in enumerate(line)])
            for k,line in enumerate(updated):
                assert line[-1] == 2*k+3
                assert all(a-b in (0,1) for a,b in zip(line,line[1:]))
                if k:
                    assert all(a<b for a,b in zip(updated[k-1],line))
            count += 1
        propagate(0,[])
    return count


if __name__ == '__main__':
    for n in range(1,61):
        check_paths(n)
    print('60 exact path rows')
    print(sum(exhaust(r,s) for r,s in [(5,3),(6,2),(3,6)]),'insertions')
    print(check_top(4),'top insertions')
