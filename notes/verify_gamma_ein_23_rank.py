"""Check a specialization of the cyclic row on symmetric and mixed products."""
import sympy as sp


def determinant(offset):
    base = 6*10
    rows = [sp.eye(5).row(j) for j in range(3)]
    out = []
    for t in range(6*11+offset+1):
        if t>=3:
            b = 6*sp.eye(5).row(3)/sp.rf(base//2+1,t//2) if t%2==0 else sp.zeros(1,5)
            c = 6*sp.eye(5).row(4)/sp.rf(base//3+1,t//3) if t%3==0 else sp.zeros(1,5)
            rows.append((2*rows[t-2]+3*rows[t-3]+b-c)/(base+t))
        if t%6==offset:
            out.append([rows[t][i]*rows[t][j] for i in range(3) for j in range(i,5)])
    p = 1000003
    mat = sp.Matrix([[int(z.p)*pow(int(z.q),-1,p)%p for z in row] for row in out])
    return int(mat.det())%p


if __name__=='__main__':
    for r in range(6):
        d=determinant(r)
        print(r,d)
        assert d
