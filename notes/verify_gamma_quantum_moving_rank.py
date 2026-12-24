from math import comb
from functools import cache


def test(M,p,N,collect=False):
    n = 11*M
    alpha = M*M*pow(64,-1,p)%p
    def add(v,c,w):
        c %= p
        for t in range(8):
            v[t] += c*w[t]

    @cache
    def moment(a,b):
        v = [0]*8
        if b>=2:
            for i in range(a+1):
                for j in range(b-1):
                    add(v,4*comb(a,i)*(-1)**(a-i)*comb(b-2,j),moment(i+2,j))
        elif a>=4:
            add(v,2,moment(a-1,b))
            add(v,-1,moment(a-2,b))
            for i in range(a-3):
                c = alpha*comb(a-4,i)*2**(a-4-i)
                for x,y,m in [(0,0,n*n),(2,0,1),(0,2,1),(1,1,2),(1,0,-2*n),(0,1,-2*n)]:
                    add(v,c*m,moment(i+x,b+y))
        else:
            v[2*a+b] = 1
        return [x%p for x in v]
    pivots = {}
    out = []
    coeffs = [1]
    for s in range(N):
        v = [0]*8
        for i,c in enumerate(coeffs):
            add(v,c,moment(i,0))
        if collect:
            out.append([x*pow(M,i//2+i%2-2*s,p)%p for i,x in enumerate(v)])
        row = [v[i]*v[j]%p for i in range(8) for j in range(i,8)]
        for i,a in enumerate(row):
            if not a:
                continue
            if i not in pivots:
                pivots[i] = [x*pow(a,-1,p)%p for x in row]
                break
            row[:] = [(x-a*y)%p for x,y in zip(row,pivots[i])]
        if len(pivots)==36:
            return s+1
        for _ in range(2):
            coeffs = [0]+coeffs
            for j in range(len(coeffs)-1):
                coeffs[j] = (coeffs[j]-s*coeffs[j+1])%p
    return out if collect else -len(pivots)


if __name__ == "__main__":
    for p in (1009,10007):
        print(p,test(16,p,40))
