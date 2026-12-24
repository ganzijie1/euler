"""Locate failed scales by a certified continued fraction filter."""
from flint import ctx,arb,fmpz
from verify_gamma_bt_binetfinite import floor_sum


def gap_certificate():
    ctx.prec = 6000
    b = 1<<5800
    a = int((arb.const_euler()*b).floor().unique_fmpz())
    x,y = a,b
    v0,v = 1,0
    done = set()
    while v.bit_length() <= 2703:
        for k in (1104,1350):
            q = 1<<(2*k+1)
            if not v or v >= 2*q or y*128*q>b:
                continue
            u = (a*v+b//2)//b
            assert 0 < a*v-b*u
            # V differs from gamma by < 1/(100*(1+384*q*q)).
            # For t*v^{-1} residues, the nearest negative shift is -q/v.
            assert 384*q*q*((a+1)*v-b*u)+b*v < b*q
            print("independent gap", k, "bits",v.bit_length(),"residue",v%1000000007)
            done.add(k)
        t,r = divmod(x,y)
        v0,v = v,v0+t*v
        x,y = y,r
    assert done == {1104,1350}


def candidates(last):
    # Work with the exact dyadic floor x of gamma at this precision.
    bits = 4*last+60
    ctx.prec = bits+100
    den = fmpz(1)<<bits
    num = (arb.const_euler()*den).floor().unique_fmpz()
    x,y = num,den
    v0,v = 1,0
    while y and v < 2**(2*last+2):
        k = max(14,2*((v.bit_length()+1)//4))
        while v and k<=last:
            q = 1<<(2*k+1)
            assert v < 2*q
            if y*128*q>den:
                break
            yield k
            k += 2
        t,r = divmod(x,y)
        x,y = y,r
        v0,v = v,v0+int(t)*v


def count(k):
    q = 1<<(2*k+1)
    ctx.prec = 6*k+120
    half = arb("0.5")
    g = [(half+2**j).digamma()-half.digamma() for j in range(k,k+6)]
    w = [1,-40,528,-2560,4096]
    val = sum(w[i]*((k+i+3)*g[i]-(k+i+2)*g[i+1]) for i in range(5))/2025
    den = fmpz(1)<<(5*k+30)
    num = (val*den).floor().unique_fmpz()
    n = 384*q
    a,b,m = 5*num*q,5*num*(q+1),5*den*q
    def total(sign):
        c = 2*den+sign*5*(1+q*n)
        return floor_sum(n,m,a,b+c)-floor_sum(n,m,a,b-c-1)
    lo,hi = total(-1),total(1)
    assert lo == hi
    return int(lo)


if __name__ == "__main__":
    import sys
    last = int(sys.argv[1]) if len(sys.argv)>1 else 2000
    gap_certificate()
    if "--full" in sys.argv:
        print("failed scales", [k for k in range(2,last+1,2) if count(k)==0])
        sys.exit(0)
    rows = sorted(set(candidates(last)))
    print("candidate scales", len(rows), flush=True)
    for k in rows:
        print(k,count(k),flush=True)
