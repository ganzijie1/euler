"""Ranks of trapezoid constraints for preserving inverse even moments."""
from sympy import divisors
from math import prod

def rows(start,end,order):
    for q in range(2,end-start+1):
        ds=divisors(q)
        if len(ds)<=order:
            continue
        for d in ds[order:]:
            nodes=ds[:order]+[d]
            for x in range((-start)%q,end-start-q+1,q):
                row={}
                for r in nodes:
                    c=r*pow(prod(r*r-t*t for t in nodes if r!=t),-1,prime)%prime
                    for i in range(0,q+1,r):
                        row[x+i]=(row.get(x+i,0)+c*(1 if i in (0,q) else 2))%prime
                yield row

prime=1000000007
def basis(start,end,order):
    piv={}
    for a in rows(start,end,order):
        while a:
            k=min(a)
            if not a[k]:
                del a[k]
                continue
            if k not in piv:
                u=pow(a[k],-1,prime)
                piv[k]={i:v*u%prime for i,v in a.items() if v%prime}
                break
            c=a[k]
            for j,v in piv[k].items():
                a[j]=(a.get(j,0)-c*v)%prime
    return piv

if __name__=='__main__':
    for order in (1,2,3):
        for L in (60,120,240,480):
            start=1000001
            piv=basis(start,start+L,order)
            free=[i for i in range(L+1) if i not in piv]
            print(order,L,len(free),free[:15],flush=True)
