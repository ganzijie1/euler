from verify_gamma_cm_gregoryterminal import data,lcm
from sympy import factorint,primerange
from math import comb
def check(p):
    T,D,b=data(p)
    t=[int(D[1]*v) for v in T[1:]]
    V=[0]+[sum((-1)**j*comb(a-1,j)*t[j-1] for j in range(1,a)) for a in range(1,p+1)]
    from math import gcd
    g=gcd(D[1],*(V[a]-V[a//q]-V[q] for a in range(2,p+1) for q in factorint(a)))
    def middle(lo,hi):
        w=1
        while w*8<p:w*=2
        z=V[2*w]-V[w]
        v=V[w]-(w.bit_length()-1)*z
        out=D[1]
        for a in range(lo,hi+1):
            r=V[a]-v
            for q,k in factorint(a).items():
                i=0
                while q<<i<lo:i+=1
                assert q<<i<=hi
                r-=(V[q<<i]-v-i*z)*k
            out=gcd(out,r)
        return out
    g1=middle((p+7)//8,3*p//4)
    g2=middle((p+31)//32,15*p//16)
    assert g2==g,(p,g,g1,g2)
    return g1==g,g
if __name__=='__main__':
    rows=[(p,*check(p)) for p in primerange(11,401)]
    print(len(rows),sum(r[1] for r in rows),[(p,g) for p,ok,g in rows if g>1])
