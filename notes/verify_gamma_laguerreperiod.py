from mpmath import mp as m

m.dps = 42
def r(s, lam=1):
    return m.gamma(1+s)**2*m.hyperu(1+s, 1, lam)

def t(s, v):
    lam = 1/v
    g = m.gamma(1+s)
    c = m.expm1(-2j*m.pi*s)/(2j*m.pi)
    return v**s*(g*m.hyp1f1(-s,1,-lam)+c*m.exp(-lam)*r(s,lam))

def q(s):
    return t(s,m.mpf(1))

def check(s):
    z = q(s)
    k = m.quad(lambda v:(z-t(s,v))/(1-v),[0,m.mpf('0.2'),1],method='gauss-legendre',maxdegree=6)
    c = m.hyper([1,2],[s+3,s+3],-1)/((s+1)*(s+2))**2
    a = (2*m.digamma(s+1)+m.euler)*z+1/(s+1)**2-m.diff(q,s)-k-c
    err = abs(a-m.exp(-1-2j*m.pi*s)*r(s))
    w = abs(q(s+1)*r(s)-q(s)*r(s+1)-m.gamma(1+s)**2)
    print(s, m.nstr(err, 5), m.nstr(w, 5), flush=True)
    assert max(err,w) < m.mpf('1e-28')

for s in [m.mpf('-0.5'), m.mpf('0.25'), m.mpc('1.3','0.2'), m.mpf(3)]:
    check(s)
