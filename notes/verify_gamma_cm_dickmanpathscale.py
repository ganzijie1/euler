import mpmath as mp
mp.mp.dps=58
p=mp.pi
b=mp.mpf(2)
def path(y,u,s):
    def line(x):
        return x**u*mp.exp(-x)/(y-x)
    def arc(theta):
        x=y+y/2*mp.exp(1j*theta)
        return -1j*x**u*mp.exp(-x)
    return mp.exp(y)*(mp.quad(line,[0,y/2])+mp.quad(arc,[s*p,0])+mp.quad(line,[3*y/2,mp.inf]))/mp.gamma(1+u)
def rhs(y,u,s):
    return (mp.gamma(1-u)*y**u*mp.exp(1j*s*p*u)-1)/u+sum(y**n/(mp.factorial(n)*(n-u)) for n in range(1,200))
for j in range(4):
    y=b**j
    for u in [mp.mpf(1)/3,-mp.mpf(1)/5,mp.mpc('0.2','0.1')]:
        for s in [1,-1]:
            assert abs(path(y,u,s)-rhs(y,u,s))<mp.mpf('1e-39')
for r in range(1,8):
    u=mp.taylor(lambda x: 1/mp.gamma(1+x),0,r)
    def d(j):
        return sum(u[r-i]*(j*mp.log(b))**i/mp.factorial(i) for i in range(r+1))
    def diff(j,l):
        return sum((-1)**(l-i)*mp.binomial(l,i)*d(j+i) for i in range(l+1))
    for j in range(6):
        assert abs(diff(j,r-1)/mp.log(b)**(r-1)-(2*j+r-1)*mp.log(b)/2-mp.euler)<mp.mpf('1e-44')
print('path checks 24, differences 42')
