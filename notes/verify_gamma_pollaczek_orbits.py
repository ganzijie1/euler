from sys import argv


def value(order, t):
    a, b = 1, 1
    for k in range(1, order-1):
        a, b = b, (t if k%2 else 1)*b-k*(k+1)//2*a
    return b


def scan(limit):
    bits = (2*limit**2).bit_length()
    mod = 1 << bits
    mask = mod-1
    a = b = [1]+[0]*(bits-1)
    found = []
    for k in range(1, limit-1):
        p = k*(k+1)//2
        c = [(u-p*v) & mask for u,v in zip(b,a)]
        if k%2:
            c[1:] = [(u+v) & mask for u,v in zip(c[1:],b)]
        a,b = b,c
        order = k+2
        if order%4 != 3:
            continue
        assert b[0]%2 == 0 and b[1]%2 == 1
        h, d = 0, 1
        while d < bits:
            d *= 2
            m = 1 << min(bits, d)
            f, df = 0, 0
            for v in reversed(b[:d+1]):
                df, f = (df*h+f)%m, (f*h+v)%m
            h = (h-f*pow(df, -1, m))%m
        t = 1+h
        assert sum(v*pow(h,i,mod) for i,v in enumerate(b))%mod == 0
        if t < 2*order**2 and not any(value_mod(order,t,l) for l in (1000003, 1000033, 1000037)):
            if value(order,t) == 0:
                found.append((order,t))
        if order < 60:
            assert all((order,j) in found for j in range(1,2*order**2,2)
                       if value(order,j)==0)
    print(limit, bits, found)


def value_mod(order, t, l):
    a, b = 1, 1
    for k in range(1, order-1):
        a, b = b, ((t if k%2 else 1)*b-k*(k+1)//2*a)%l
    return b


if __name__ == '__main__':
    scan(int(argv[1]) if len(argv)>1 else 4096)
