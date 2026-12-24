"""Independent verification with exact counts of multiples in a short arc."""
from flint import ctx, arb


def floor_sum(n,m,a,b):
    total = 0
    while True:
        c,a = divmod(a,m)
        d,b = divmod(b,m)
        total += c*(n-1)*n//2+d*n
        if a*n+b<m:
            return total
        n,b = divmod(a*n+b,m)
        m,a = a,m


def test(limit):
    bits = limit+256
    ctx.prec = bits+256
    h = int((arb.const_euler()*(1<<bits)).floor().unique_fmpz())
    data = h.to_bytes(bits//8,'big')
    print((h>>96)%1000000007,flush=True)
    count = current = 0
    maximum = (0,0)
    small = run = 0
    longest = (0,0)
    for n in range(128,limit+1):
        start,offset = divmod(n+2,8)
        y = int.from_bytes(data[start:start+13],'big')>>(8-offset)
        m = 1<<96
        allowed = (m-1)//(4*n+4)+2*n
        hits = floor_sum(n,m,y,y+allowed)-floor_sum(n,m,y,y-allowed-1)
        bound = (7*m-1)//(17*n+17)+2*n
        nearby = floor_sum(n,m,y,y+bound)-floor_sum(n,m,y,y-bound-1)
        if nearby:
            run += 1
            if run>longest[0]:
                longest = run,n
        else:
            small += 1
            run = 0
        if hits:
            current += 1
            if current>maximum[0]:
                maximum = current,n
        else:
            count += 1
            current = 0
    print(count,maximum)
    print('7/17',small,longest)


if __name__=='__main__':
    for n in range(1,23):
        for x in range(85):
            for t in (-5,6):
                assert floor_sum(n,64,x,t)==sum((x*i+t)//64 for i in range(n))
    test(1000000)
