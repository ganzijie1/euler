"""Signed carries from Bernoulli residues, including changes of scale."""
from math import lcm
from flint import fmpq, arb, ctx


def nearest(z):
    return int((z+fmpq(1,2)).floor())


def midpoint(z,bits):
    den=1<<bits
    return fmpq(2*(den*z).floor()+1,2*den)


def run(limit):
    ctx.prec=5*limit
    g=arb.const_euler()
    scale=2
    previous=0
    seen={}
    changed=[]
    for n in range(2,limit+1):
        new=2*lcm(scale//2,n)
        jump=new//scale
        scale=new
        if jump==1 or n<16:
            continue
        k=n.bit_length()-1
        m=1<<k
        if m!=previous:
            corr=fmpq(0)
            for t in range(m-1,0,-1):
                corr=(corr+(k*4**t-k+1)*fmpq.bernoulli(2*t)/(2*t))/(m*m)
        residue=scale*corr-nearest(scale*corr)
        actual=int((scale*g+arb(1)/2).floor().unique_fmpz())
        assert abs(scale*g-actual-residue)<arb(1)/100,(n,float(scale*g-actual),float(residue))
        if previous:
            carry=nearest(jump*last-residue)
            short=nearest(jump*midpoint(last,jump.bit_length()+1)-midpoint(residue,1))
            assert short==carry
            assert carry==actual-jump*old
            assert abs(carry)<jump
            if m!=previous:
                changed.append((n,carry))
            else:
                assert carry==nearest(jump*last)
            seen[0 if carry==0 else 1 if carry>0 else -1]=seen.get(
                0 if carry==0 else 1 if carry>0 else -1,0)+1
        previous,last,old=m,residue,actual
    print(seen,changed)


if __name__=='__main__':
    run(2048)
