"""Rigorous sufficient spacing for Karpukhina's Fejer test."""
import sys
from flint import arb,ctx


def distance(x,y,n):
    b,d = 0,1
    while d<=n and y:
        q,r = divmod(x,y)
        x,y = y,r
        b,d = d,b+q*d
    return x if d>n else 0


def count(limit):
    bits = limit+160
    ctx.prec = bits+120
    h = int((arb.const_euler()*(1<<bits)).floor().unique_fmpz())
    data = h.to_bytes((bits+7)//8,'big')
    total = streak = 0
    worst = (0,0)
    scale = 1<<96
    small = run = 0
    longest = (0,0)
    pairs = 0
    for n in range(128,limit+1):
        byte,off = divmod(bits-n-2-96,8)
        end = len(data)-byte
        y = (int.from_bytes(data[end-13:end],'big')>>off) % scale
        sep = distance(scale,y,n)
        if 17*(n+1)*(sep-2*n)>=7*scale:
            small += 1
            run = 0
        else:
            assert 17*(n+1)*(sep+2*n)<7*scale
            run += 1
            if run>longest[0]:
                longest = run,n
        if 4*(n+1)*(sep-2*n)>=scale:
            total += 1
            streak = 0
        else:
            assert 4*(n+1)*(sep+2*n)<scale
            pairs += int(streak>0)
            streak += 1
            if streak>worst[0]:
                worst = (streak,n)
    print(limit,total,worst,h%1000000007)
    print('7/17',small,longest)
    print('1/4 adjacent failures',pairs)


if __name__=='__main__':
    for n in range(1,26):
        for y in range(128):
            assert distance(128,y,n)==min(min(i*y%128,-i*y%128) for i in range(1,n+1))
    count(int(sys.argv[1]) if len(sys.argv)>1 else 1000000)
