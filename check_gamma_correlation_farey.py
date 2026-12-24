"""Rigorous interval checks for harmonic phases at logarithmic convergents."""
from flint import arb, ctx


def convergents(alpha, bits):
    a = int((alpha*(1<<bits)).floor().unique_fmpz())
    lo,hi = (a,1<<bits),(a+1,1<<bits)
    prev,q = 1,0
    while lo[1] and hi[1]:
        c,r = divmod(*lo)
        d,s = divmod(*hi)
        if c!=d:
            break
        prev,q = q,c*q+prev
        yield q
        lo,hi = (lo[1],r),(hi[1],s)


def separation(y,scale,bound):
    x = scale
    prev,q = 0,1
    while q<=bound and y:
        c,r = divmod(x,y)
        x,y = y,r
        prev,q = q,c*q+prev
    return x if q>bound else 0


def verify(limit):
    bits = 2*limit+128
    ctx.prec = bits+96
    scale = 1<<bits
    g = int((arb.const_euler()*scale).floor().unique_fmpz())
    for k in (2,3):
        count = passed = extra = 0
        for t in convergents(arb(k).log(),bits):
            if t.bit_length()>limit:
                print(k,count,passed,extra,'first excluded bit length',t.bit_length())
                break
            if t<2**32:
                continue
            count += 1
            D = 1<<(t.bit_length()//4+1)
            a = separation(g*t%scale,scale,D)
            err = D*(t+scale//t+1)
            passed += a>err and (a-err)**2*t>scale**2
            u = t<<((t.bit_length()-1)//10)
            bound = 1<<(u.bit_length()//4+1)
            b = separation(g*u%scale,scale,bound)
            error = bound*(u+scale//u+1)
            extra += b>error and (b-error)**2*u>scale**2
        else:
            raise ArithmeticError('insufficient common prefix')


if __name__=='__main__':
    verify(1024)
