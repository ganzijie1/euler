from flint import fmpz_mat
from random import Random


def test_rank(h,t,j):
    n = (t+1)*(j*t+1)
    assert len(h)==n
    rows = [[x**i << ((max(h)-x)*r) for x in h]
            for i in range(t+1) for r in range(j*t+1)]
    assert fmpz_mat(rows).rank()==n


if __name__=='__main__':
    rng = Random(23)
    count = 0
    for t in range(1,5):
        for j in range(1,4):
            n = (t+1)*(j*t+1)
            for h in (list(range(n)),rng.sample(range(2*n),n),rng.sample(range(3*n),n)):
                test_rank(h,t,j)
                count += 1
    print(count)
