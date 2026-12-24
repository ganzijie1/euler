from mpmath import mp
mp.dps=90

def check(b):
    q=mp.mpf(1)/b
    a=mp.log(b)
    terms=mp.ceil(210/a)
    for l in [3,4,5,7,12]:
        r=mp.mpf(1)/l
        def f(t):
            return q**t/(1+q**t)
        delta=r-mp.mpf('0.5')+mp.fsum(f(j+r)-f(j+1-r) for j in range(int(terms)))
        fourier=-mp.fsum(2*mp.pi/a*mp.sin(2*mp.pi*j*r)/mp.sinh(2*mp.pi**2*j/a) for j in range(1,100))
        assert abs(delta-fourier)<mp.mpf('1e-80')
        print(b,l,mp.nstr(delta,12),mp.nstr(abs(delta-fourier),3))

for b in [2,4,10,100]:
    check(b)
