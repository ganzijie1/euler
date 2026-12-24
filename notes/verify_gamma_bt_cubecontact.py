from functools import cache
from sympy import Rational, bernoulli, Matrix


@cache
def g(a, k):
    return bernoulli(k)/(k*a**k) if k >= 2 and k%2 == 0 else Rational(0)


def rows(scales, h, m, n):
    cols = range(m+1)
    neg = [[g(a,k+l) for k in cols] for a in scales for l in range(1,h+1)]
    positive = []
    for a in scales:
        v = [0]
        for k in range(1,m+1):
            v.append(v[-1]*n+g(a,k))
        positive.append(v)
    return neg+positive+[[n**k for k in cols]]


def rankmod(mat,p=1000000007):
    pivots = {}
    for row in mat:
        v = [int(q.numerator)*pow(int(q.denominator),-1,p)%p for q in row]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in pivots:
                inv = pow(v[j],-1,p)
                pivots[j] = [a*inv%p for a in v]
                break
            v = [(a-v[j]*b)%p for a,b in zip(v,pivots[j])]
    return len(pivots)


def run():
    total = 0
    for scales in [(1,2),(1,2,4),(1,2,4,8),(1,4,16),(1,2,32,64)]:
        r = len(scales)
        for h in range(1,8):
            m = 2*r*((h+2)//2)
            for n in (64,65,66):
                mat = rows(scales,h,m,n)
                assert rankmod(mat)==r*(h+1)+1
                total += 1
    print('full rank',total)
    def v2(n):
        n = abs(int(n))
        assert n
        return (n & -n).bit_length()-1
    checks = 0
    for scales in [(1,2),(3,10,12),(1,2,32,64)]:
        for h in range(8):
            H = max(2,1 << h.bit_length())
            pairs = [(i*H-b,i) for i in range(1,len(scales)+1) for b in range(h+1)]
            det = Matrix([[g(a,k+l) for k,_ in pairs]
                          for a in scales for l in range(h+1)]).det(method='domain-ge')
            expect = -(h+1)*sum(1+v2(i*H)+v2(a)*i*H for i,a in enumerate(scales,1))
            assert v2(det.p)-v2(det.q) == expect
            checks += 1
    print('exact determinant valuations', checks)
    tight = 0
    for scales in [(1,2),(3,10,12),(1,2,32,64)]:
        for m in range(1,10):
            size = m*len(scales)
            mat = Matrix([[g(a,2*(k+l)) for k in range(1,size+1)]
                          for a in scales for l in range(m)])
            det = mat.det(method='domain-ge')
            val = -2*size
            for j,a in enumerate(scales):
                block = range(j*m+1,(j+1)*m+1)
                val -= 2*v2(a)*(sum(block)+m*(m-1)//2)
                q = 2
                while q <= size+m:
                    val -= sum(min(sum(k%q==i for k in block),
                                   sum((-l)%q==i for l in range(m))) for i in range(q))
                    q *= 2
            assert v2(det.p)-v2(det.q)==val
            tight += 1
    print('consecutive blocks',tight)


if __name__=='__main__':
    run()
