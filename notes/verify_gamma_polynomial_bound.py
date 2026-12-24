"""Rigorous finite exclusion of small polynomial values at Euler's constant."""
from flint import arb,ctx,fmpz,fmpz_mat
from sys import argv

def certify(d,digits):
    H=fmpz(10)**digits
    m=(d+1)*(H.bit_length()+20)
    M=fmpz(1)<<m
    with ctx.workprec(m+128):
        g=arb.const_euler()
        vals=[(M*g**j).floor().unique_fmpz() for j in range(1,d+1)]
    assert None not in vals
    if 'bessel' in argv:
        from verify_gamma_million_bessel import source
        lo=source(m+128)
        for j,v in enumerate(vals,1):
            shift=(m+128)*j-m
            assert (lo**j>>shift)==v==((lo+1)**j>>shift)
    rows=[[fmpz(i==j) for j in range(d)]+[fmpz(0)] for i in range(d+1)]
    rows[d][d]=fmpz(1)
    B=fmpz_mat(rows)
    prev=0
    for b in range(0,m+224,224):
        b=min(b,m)
        inc=b-prev
        delta=[(v>>(m-b))-((v>>(m-prev))<<inc) for v in vals]
        for i in range(d+1):
            B[i,d]=(B[i,d]<<inc)+sum(B[i,j]*delta[j] for j in range(d))
        size=max(x.bit_length() for x in B.entries())
        shift=max(0,size-384)
        R=fmpz_mat([[v>>shift for v in row] for row in B.tolist()])
        _,T=R.lll(transform=True)
        B=T*B
        prev=b
    assert abs(B.det())==M
    for row in B.tolist():
        assert (row[d]-sum(row[j]*vals[j] for j in range(d)))%M==0
    adj=(B.inv()*M)
    dual=fmpz_mat([[v.numerator for v in row] for row in adj.tolist()])
    assert B*dual==fmpz_mat([[M*int(i==j) for j in range(d+1)] for i in range(d+1)])
    cost=max(sum(abs(dual[i,j]) for i in range(d))+(d+1)*abs(dual[d,j]) for j in range(d+1))
    assert H*cost<M
    print('degree',d,'digits',digits,'scale bits',m,'margin bits',m-(H*cost).bit_length())

if __name__=='__main__':
    certify(int(argv[1]),int(argv[2]))

