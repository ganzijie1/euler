"""Rational certificate for the uniform approximation constant."""
from fractions import Fraction as F

a,b,c,d,e = map(F,[
    '-0.088213660591053076902930472331657646',
    '-0.014847552209605835534578964656559234',
    '0.694671711360977539942481511777040931',
    '-1.542199478909632921825410735427063321',
    '1.918689057875816736377729162227880146'])
roots = list(map(F,[
    '0.023907732974316492389759588131115337',
    '0.236200678024031102461781475396398789',
    '0.592245478995132897961389473143531794',
    '0.888033149368552204139810607898408748']))
eps = F(1,10**30)
Elo = F('18309843.150674459357007')
Ehi = F('18309843.150674459357009')

def log_small(x):
    z = (x-1)/(x+1)
    assert abs(z)<=F(1,3)
    return 2*sum(z**i/i for i in range(1,101,2))

def log_mid(x):
    j = 0
    while x<1:
        x *= 2
        j += 1
    assert j<=11
    return log_small(x)-j*log_small(F(2))

def derivative(x):
    return 6*x**6-b-c*x-2*d*x**2-4*e*x**4

for x in roots:
    assert derivative(x-eps)*derivative(x+eps)<0
for i,x in enumerate([F(1,1152),*roots,F(1)]):
    err = x**6-a-b*log_mid(x)-c*x-d*x**2-e*x**4
    assert Elo < 32**6*err*(-1)**(i+1)
    assert 32**6*(abs(err)+100*eps)<Ehi
print(float(Elo),float(140*252/Ehi))
