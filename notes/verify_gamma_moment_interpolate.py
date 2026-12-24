from flint import fmpz_poly as Poly, fmpz
from math import comb, factorial


def val(x,p):
    if not x:
        return 1000000
    a=0
    while x%p==0:
        a+=1
        x//=p
    return a


def check(p,limit):
    t=Poly([0,1])
    u,v=Poly([1]),t
    js=range(-12,18)
    S=(0,1,p//2,p//2+1,p-1)
    rows={s:[] for s in S}
    count=0
    for i in range(2*p*(limit+1)):
        if i%2==0:
            a,s=divmod(i//2,p)
            if s in S:
                data=[u[2*(a+j)] if a+j>=0 else fmpz(0) for j in js]
                for j,x in zip(js,data):
                    assert 3*(p-1)*val(x,p)>=-2*j
                rows[s].append(data)
        u,v=v,t*v-(i+1)**2*u
    for s,block in rows.items():
        for r in range(limit+1):
            for j,x in zip(js,block[0]):
                assert 3*(p-1)*(val(x,p)-val(factorial(r),p))>=-2*j
                count+=1
            block=[[v-u for u,v in zip(a,b)] for a,b in zip(block,block[1:])]
    return count


if __name__=='__main__':
    print(sum(check(p,40) for p in (11,13,17,19)))
