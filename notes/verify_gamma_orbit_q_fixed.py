import mpmath as mp


def approx(n):
    b=mp.mpf(0)
    term=mp.mpf(1)
    for j in range(1,n+1):
        b+=term/j
        term*=mp.mpf(n-j)/n
    corr=mp.mpf(0)
    leading=mp.mpf(1)
    for r in range(1,17):
        leading*=mp.mpf(max(1,r-1))/(n*n*(2**r-1))
        term=leading
        for j in range(n+1):
            corr+=term
            term*=mp.mpf((n-j)*(j+r))/(n*(j+1))
    return b+corr


def integrate(n):
    def integrand(t):
        if not t:
            return 1+mp.mpf(1)/(n*n)
        return (mp.exp(n*mp.log1p(t/n)-t)*mp.qp(-t/(2*n*n),mp.mpf('0.5'))-mp.exp(-t))/t
    return mp.quad(integrand,[0,1,mp.sqrt(n),10*mp.sqrt(n),mp.inf])


if __name__=='__main__':
    mp.mp.dps=45
    for n in (3,9,27):
        assert abs(integrate(n)-approx(n))<mp.mpf('1e-35')
    for n in (3,9,27,81,243):
        print(n, float(mp.sqrt(n)*(4*approx(n)-2*approx(2*n*n)-mp.euler)))
    print('limit',float(4*mp.sqrt(mp.pi/2)/3))
