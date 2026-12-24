from verify_gamma_quantum_longscalar import sequence,R
def det(M):
    A=[list(row) for row in M]
    n=len(M)
    prev=R.constant(1)
    sign=1
    for i in range(n-1):
        p=next((k for k in range(i,n) if A[k][i]),None)
        if p is None:
            return R.constant(0)
        if p!=i:
            A[i],A[p]=A[p],A[i]
            sign=-sign
        for k in range(i+1,n):
            for l in range(i+1,n):
                t=A[k][l]*A[i][i]-A[i][l]*A[k][i]
                A[k][l]=t//prev
                assert A[k][l]*prev==t
        prev=A[i][i]
    return sign*A[-1][-1]
def run(mask):
    rows=[[v*w for i,v in enumerate(col) for w in col[i:]] for col in sequence(mask)]
    minors=[(-1)**i*det(rows[:i]+rows[i+1:]) for i in range(7)]
    assert minors[0] and minors[-1]
    g=minors[0]
    for v in minors[1:]:
        g=g.gcd(v)
    coeff=[v//g for v in minors]
    for i in range(6):
        assert not sum(c*r[i] for c,r in zip(coeff,rows))
    print(mask,[int(c.total_degree()) for c in coeff],flush=True)
if __name__=='__main__':
    for a in range(-1,6):
        run([int(i!=a) for i in range(6)])
