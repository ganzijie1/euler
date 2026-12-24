from flint import arb,ctx,fmpq
from math import comb


def error(J,L):
    coeff=[(-1)**(J+i-1)*i**(2*J+1)*comb(2*L,L-i) for i in range(1,L+1)]
    norm=sum(coeff)
    assert norm>0
    for k in range(1,2*J,2):
        assert sum(a//i**k for i,a in enumerate(coeff,1))==0
    ctx.prec=norm.bit_length()+180
    total=sum(a*arb(i).log() for i,a in enumerate(coeff,1))/norm
    return total+(2*arb.pi()).log()-fmpq.harmonic(2*J)-arb.const_euler()


if __name__=='__main__':
    ctx.prec=150
    y=(2*arb.const_euler()).exp()/arb.pi()
    print(float(y),float(y*(1/y).tan()))
    for J in (12,24,48,96):
        e=[error(J,L) for L in (J+1,5*J//4,3*J//2,2*J)]
        print(J,[round(float(x),7) for x in e])
        assert e[1]>0 and e[-1]<0
