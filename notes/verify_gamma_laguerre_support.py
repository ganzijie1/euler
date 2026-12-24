from flint import arb,ctx,fmpz
from sympy import primerange
from collections import defaultdict
import networkx as nx


def data(n):
    L=fmpz(1)
    powers=[]
    for p in primerange(n+1):
        d=p
        while d*p<=n:
            d*=p
        L*=d
        powers.append((p,d))
    ctx.prec=L.bit_length()+128
    a=(arb.const_euler()*L+arb(1)/2).floor().unique_fmpz()
    assert a is not None
    g=int(a.gcd(L))
    den=L//g
    need=[]
    for p,d in powers:
        while g%p==0:
            d//=p
            g//=p
        if d>1:
            need.append(d)
    assert g==1
    return den,need


def check(n):
    den,need=data(n)
    taken=set()
    count=0
    for d in sorted(need,reverse=True):
        choices={j//2 for j in range(d,n+1,d)}
        if not taken.intersection(choices):
            taken.update(choices)
            count+=1
    labels=defaultdict(list)
    large=[d for d in need if d*d>n]
    for d in large:
        for j in range(d,n+1,d):
            labels[j//2].append(d)
    G=nx.Graph()
    witness={}
    for m,a in labels.items():
        assert len(a)<=2
        if len(a)==2:
            G.add_edge(*a)
            witness[frozenset(a)]=m
    leaves=[v for v in G if len(G[v])==1]
    pairs=0
    picked=set()
    matched=set()
    while leaves:
        v=leaves.pop()
        if v not in G or not G[v]:
            continue
        u=next(iter(G[v]))
        picked.add(witness[frozenset((u,v))])
        matched.update([u,v])
        leaves.extend(w for w in G[u] if len(G[w])==2)
        G.remove_nodes_from([u,v])
        pairs+=1
    G.remove_nodes_from(list(nx.isolates(G)))
    print(n,den.bit_length(),count,len(need),len(large),pairs,len(G),flush=True)
    for c in nx.connected_components(G):
        for u,v in nx.max_weight_matching(G.subgraph(c),maxcardinality=True):
            picked.add(witness[frozenset((u,v))])
            matched.update([u,v])
            pairs+=1
    small=set(need)-set(large)
    for d in set(large)-matched:
        def score(m):
            return sum(2*m*(2*m+1)%u==0 for u in small)
        picked.add(max((j//2 for j in range(d,n+1,d)),key=score))
    assert len(picked)==len(large)-pairs
    assert {d for m in picked for d in labels[m]}==set(large)
    extra=[d for d in small if all(2*m*(2*m+1)%d for m in picked)]
    print('range',len(picked),len(picked)+len(extra),small,extra,flush=True)


if __name__=="__main__":
    for n in (999,9999,99999,999999):
        check(n)
