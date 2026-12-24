from check_gamma_bessel_period import pair
from check_gamma_bessel_beta import combined


def valuation(a):
    a = abs(int(a))
    assert a
    return (a & -a).bit_length()-1


if __name__ == '__main__':
    count = 0
    for k in range(4,7):
        x = 2**k
        vals = []
        for n in range(3*x,3*x+10):
            for z in [x*x,4*x*x]:
                assert valuation(pair(n,z)[0]) == 4*n
            val = combined(k,n)
            for prev in vals:
                diff = prev-val
                assert diff > 0
                assert valuation(diff.p)-valuation(diff.q) >= (12*k-18)*x
                assert prev.q*val.q > 2**((12*k-5)*x)
                count += 1
            vals.append(val)
    assert pow(4,25,83)==69
    for n in [2,85,168]:
        assert all(a%83==0 for a in pair(n,69))
    print(count, 'pairs passed')
