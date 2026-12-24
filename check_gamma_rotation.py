from flint import fmpz_mat, fmpq_mat
from math import lcm
from fractions import Fraction as Q


def verify(n):
    dim = 5*n
    d = [4*j*(j+1)*(2*j+1) for j in range(n, 6*n)]
    rows = []
    for i in range(2*n, 6*n):
        row = [0]*dim
        row[i-n] = 2*(2*i+1)
        row[i//2-n] = -(i//2+1-i%2)
        rows.append(row)
    for j in range(n, 2*n):
        row = [0]*dim
        row[j-n] = -(2*j+1)
        for i in range(3*j,3*j+3):
            row[i-n] = 3*(2*i+1)
        rows.append(row)
    mat = fmpz_mat(rows)
    p = lcm(*d)
    col = fmpz_mat([[p//x] for x in d])
    assert mat.rank() == dim-1 and mat*col == fmpz_mat(dim, 1)
    # A single reciprocal of the lcm tests all prime powers.
    u = [0]*dim
    m = 1
    steps = []
    for x in d:
        m2 = lcm(m, x)
        steps.append((m2//m,m2//x))
        m = m2
    t = 1
    for i in reversed(range(dim)):
        r, f = steps[i]
        u[i] = t if i == 0 else t*pow(f,-1,r)%r
        t = (t-u[i]*f)//r
    assert fmpz_mat([u])*col == fmpz_mat([[1]])
    # Strong connectivity makes any one of the average rows redundant.
    square = fmpq_mat(rows[:-1]+[[1]*dim]).transpose()
    coeff = square.solve(fmpq_mat([[x] for x in u]))
    rounded = [round(Q(str(coeff[i,0]))) for i in range(dim-1)]+[0]
    v = fmpz_mat([u])-fmpz_mat([rounded])*mat
    assert v*col == fmpz_mat([[1]])
    height = max(map(abs,v.entries()))
    assert height <= 100*n
    print(n, dim-1, height, flush=True)


if __name__ == '__main__':
    for n in [1,2,3,5,8,13,21,32,50,64]:
        verify(n)
