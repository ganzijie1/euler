"""Verify the reduced system using the original binomial moment rows."""
from math import comb
from flint import nmod_mat
from sympy import primerange


def check(p, end, weights):
    nodes = range(p+1, end+1)
    rows = []
    for ell in primerange(end+1):
        row = [0]*len(nodes)
        power = ell
        while power <= end:
            for i in range((-p-1)%power, len(nodes), power):
                row[i] += 1
            power *= ell
        rows.append(row)
    scale = []
    for t in nodes:
        d = comb(t+p-2,p-1)
        scale.append(pow(d//p,-1,p) if d%p == 0 else 0)
    for i in range(p-1):
        rows.append([(a*comb(t-1,i))%p for t,a in zip(nodes,scale)])
    mat = nmod_mat(rows,p)
    assert mat.rank() == len(rows)
    vec = nmod_mat(len(nodes),1,[weights.get(t,0) for t in nodes],p)
    assert mat*vec == nmod_mat(len(rows),1,p)
    value = sum(a*sum(pow(n,-1,p) for n in range(1,(t-1)//p+1))
                for t,a in weights.items())%p
    assert value != 0
    print(p,end,len(rows),len(nodes),value)
    return value


if __name__ == '__main__':
    for p in (37,41,53,79,101):
        val = check(p,16*p,{2*p:-1,4*p:4,8*p:-5,16*p:2})
        assert val == 248*pow(45045,-1,p)%p
        weights = {}
        for t,a in [(p+1,3),(2*p+1,-5),((3*p+1)//2,-4),((5*p+1)//2,6)]:
            weights[t] = -a
            weights[2*t] = a
        assert check(p,5*p+1,weights) == -pow(20,-1,p)%p
