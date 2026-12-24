"""Cross-check the odd reciprocal sums via digamma with Arb enclosures."""
from flint import arb,ctx
from verify_gamma_bt_binetfinite import successes


def verify(last):
    ctx.prec = 6*last+160
    base = arb("0.5")
    g = [(base+2**j).digamma()-base.digamma() for j in range(last+6)]
    v = [(j+3)*g[j]-(j+2)*g[j+1] for j in range(last+5)]
    for factor in (4,4,16,16):
        v = [(factor*b-a)/(factor-1) for a,b in zip(v,v[1:])]
    counts = []
    for k in range(2,last+1,2):
        q = 2**(2*k+1)
        den = 1 << (5*k+60)
        num = int((v[k]*den).floor().unique_fmpz())
        count = successes(num,den,q,384*q,-1)
        assert count == successes(num,den,q,384*q,1)
        counts.append(count)
    assert counts[:9] == [308,308,310,307,307,308,307,308,306]
    print("k through",last,"passed",sum(c>0 for c in counts),"of",len(counts))
    print("range",min(counts),max(counts),"failed",[2*i+2 for i,c in enumerate(counts) if c==0])


if __name__ == "__main__":
    verify(512)
