from mpmath import mp
mp.dps=90

def test(q):
    a=-mp.log(q)
    def J(r):
        return ((1 if r==0 else 0)+2*mp.fsum((2*mp.pi*k/a)**(2*r)*abs(mp.gamma(1+2j*mp.pi*k/a))**2 for k in range(1,101)))/a
    x,y,z=map(J,range(3))
    e=-z/(12*y)
    g2=12*e**2-2*y
    g3=4*e**3-e*g2
    def E(r,b):
        return 1+b*mp.fsum(k**(r-1)*q**k/(1-q**k) for k in range(1,400))
    diff=[12*(x+e)-E(2,-24),12*g2-E(4,240),-216*g3-E(6,-504)]
    print(mp.nstr(q,4),*[mp.nstr(t,14) for t in [x,y,z,max(map(abs,diff))]])
    assert max(map(abs,diff))<mp.mpf('1e-75')
for b in (2,3,4,5,10,100):
    test(mp.mpf(1)/b)
