from flint import arb,fmpq,ctx
from math import comb


def check(d):
    L=4*d
    eta=(2**(d+1)-1)*fmpq.bernoulli(d+1)/(d+1)
    numer=0
    weights=[]
    for i in range(L,0,-1):
        numer+=comb(L,i)
        weights.append((i,(-1)**(i-1)*fmpq(numer,2**L)))
    assert sum(w*i**d for i,w in weights)==eta
    for j in range(2,d,2):
        assert sum(w*i**j for i,w in weights)==0
    val=fmpq.harmonic(d)-arb(2).log()+sum(arb(i).log()*w*(2-i**d/eta) for i,w in weights)
    ratio=(val-arb.const_euler())*(3**(d+1))/arb(3).log()
    assert abs(ratio-1)<arb('0.2')
    print(d,float(ratio))


if __name__=='__main__':
    ctx.prec=1000
    for d in (5,7,11,15,21,31,45,61):
        check(d)
