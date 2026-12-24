from flint import fmpq as Q


def val(n):
    return (n & -n).bit_length()-1


u=Q(0)
tested=excluded=0
for N in range(2,65537):
    u=2*u+Q(1,N-1)
    r=val(N)
    if r<3:
        continue
    M=N>>r
    for l in range(1,M):
        bound=(l<<r)+2-3*r
        if bound>=M.bit_length():
            break
        if val(M-l)>=bound:
            excluded+=1
            break
    else:
        l=None
    if l is None or bound>=M.bit_length():
        assert val(int(u.p))-val(int(u.q))==2*r-3
        tested+=1
print(tested,excluded)
