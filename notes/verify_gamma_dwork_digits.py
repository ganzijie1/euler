"""Test digit exchanges using unit factorials computed by recursion."""
from sympy import primitive_root

def test(p,h,shift):
    m=p**h
    c=int(primitive_root(m))
    units=[1]
    for i in range(1,m+1):
        units.append(units[-1]*(i if i%p else 1)%m)
    def valunit(n):
        val=0
        unit=1
        while n:
            q,r=divmod(n,m)
            unit=unit*units[r]*(-1)**(q%2)%m
            n//=p
            val+=n
        return val,unit*(-1)**(val%2)%m
    T=[i for i in range(1,32) if i%p]
    j=0
    while p**j<max(T):
        j+=1
    g=h+2+2*j
    l=g+h+1+shift
    d=l+g
    mod=p**(g+h+shift)
    for u in T:
        a,b=[(w*p**g-1)*pow(u,-1,mod)%mod for w in (1,p if shift else c)]
        r=b+1+p**d*a
        t=b+p**d*(a+1)
        for v in T:
            # Include nonempty arbitrary digits on both sides.
            x=v*(17+p**(g+3)*r+p**(2*g+3+d+l)*29)
            y=v*(17+p**(g+3)*t+p**(2*g+3+d+l)*29)
            vx,ax=valunit(x)
            vy,ay=valunit(y)
            assert x-(p-1)*vx-(y-(p-1)*vy)==-(p-1)*shift*(v%u==0)
            if not shift:
                assert ax==ay*(c if v%u==0 else 1)%m
    return len(T)**2

print(sum(test(p,h,shift) for shift in (0,1) for p in (5,7,11,13) for h in range(1,5)), 'checks passed')

