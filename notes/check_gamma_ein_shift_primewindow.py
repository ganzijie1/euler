from math import comb
from check_gamma_ein_shift_meshlocal import valuation


def first(p,s,left=0):
    n = p-1
    mod = p**(2*p+2)
    rows = [[comb(s+i*(p-1),r-i)*p**i%mod if r>=i else 0
             for r in range(n+1)]+[int(i==left)] for i in range(n+1)]
    for r in range(n+1):
        low,j = min((valuation(row[r],p),i) for i,row in enumerate(rows))
        if low<r:
            scale = p**(r-low)
            inv = pow(rows[j][r]//p**low,-1,scale)
            for i,row in enumerate(rows):
                if i!=j:
                    z = row[r]//p**low*inv%scale
                    if z:
                        rows[i] = [(x-z*y)%mod for x,y in zip(row,rows[j])]
            rows[j] = [x*scale%mod for x in rows[j]]
        yield min(valuation(row[-1],p) for row in rows)


if __name__=='__main__':
    count = 0
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43):
        for a in range(2,9):
            for u in (1,p-1,p+1):
                for r,e in enumerate(first(p,u*p**a)):
                    assert e==max(0,(r+1)//2-a),(p,a,u,r,e)
                    count += 1
    print(count)
    count = 0
    for p in (2,3,5,7,11,13,17,19,23,29):
        for a in range(2,6):
            for left in range(1,p):
                for r,e in enumerate(first(p,p**a-left*(p-1),left)):
                    if r<left:
                        continue
                    assert e==max(0,(r-2*left+1)//2-a),(p,a,left,r,e)
                    count += 1
    print(count)
