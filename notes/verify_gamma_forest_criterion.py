"""Verify the finite gamma criterion with exact arithmetic. No gamma input."""
from check_gamma_forest_prime import verify
from math import isqrt

for s,r in [(570,5),(596,4),(693,5),(719,4),(816,5),(939,8),(1729,6),(3037,5),(7233,13),(11701,17)]:
    W,a=verify(s.bit_length()-1,s,root=r)
    m=s*(isqrt((s-1).bit_length()-1)+1)
    assert len(W)-1<=m
    W.extend([s]*(m+1-len(W)))
    # An integer upper bound in millionths, rounding every term up.
    cost=sum((10**6*s*W[i]+i**3-1)//i**3 for i in range(1,m))
    assert cost<=192*10**6
    print(s,a,m,cost,flush=True)

