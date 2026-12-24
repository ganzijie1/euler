import mpmath as mp

mp.mp.dps=65


def parameter(width):
    return mp.fprod(mp.tanh((2*j+1)*mp.pi/(8*width))**4
                    for j in range(1+int(120*width)))


def compare(m,width):
    q=mp.exp(-2*mp.pi*width)
    rho=parameter(width)
    ratio=rho**(-m)*mp.pi*m*mp.binomial(2*m,m)*q**m/mp.sqrt(mp.pi*m*(1-rho*rho))
    print(m,*[mp.nstr(x,13) for x in (width,rho/(4*q),ratio)])


for m in (16,64,256,1024,4096):
    compare(m,mp.log(m)/mp.pi)
