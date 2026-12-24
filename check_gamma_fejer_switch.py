"""Certificate for the Fejer bound at scaled spacing at least 28/17."""
from check_gamma_fejer_rows import bound,arb,ctx


def kernel(t):
    return (t.sin_pi()/(t*arb.pi()))**2


def check():
    pi = arb.pi()
    far = arb(1)/24
    for j in range(1,6):
        far += 1/(1+pi**2*(2*j+arb(45)/100)**2)-1/(pi*2*j)**2
    assert 2*far<arb(1)/16
    tail = arb(1)/16-1/(pi*2)**2-1/(pi*6)**2+arb(1)/96-1/(pi*4)**2
    # At u=2, remove central terms and the first row
    tail -= 1/(pi*2)**2
    print('tail',float(tail))
    assert tail<arb(132)/10000
    for j in range(1400,1700):
        u = arb(2*j+1,1)/1700
        for a in (1.5,2,2.5,3,3.5):
            assert bound(a,u)<arb(1)/16
        center = kernel(u)
        assert center+tail+3/(pi*4)**2<arb(1)/16
        assert center+tail+sum(1/(pi*(3+i*u))**2 for i in range(3))<arb(1)/16
        for t in range(500):
            start = 4-u+arb(2*t+1,1)/1000
            total = center+tail+sum(kernel(start+i*u) for i in range(3))
            assert total<arb(1)/16,(j,t,total)
    print('all passed')


if __name__=='__main__':
    ctx.prec = 96
    check()
