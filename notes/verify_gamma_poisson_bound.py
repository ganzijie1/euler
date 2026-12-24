"""Independent rational enclosure using a Poisson average of harmonic numbers."""
from hashlib import sha256

def logpart(v,F):
    # atanh(1/v), evaluated backward.
    m=F.bit_length()//4+1
    lo,hi=0,1
    for j in range(m-1,-1,-1):
        r=2*j+1
        lo=F//r+lo//(v*v)
        hi=(F+r-1)//r+(hi+v*v-1)//(v*v)
    return lo//v,(hi+v-1)//v

def enclose():
    x=1<<16
    F=1<<71000
    al,ah,bl,bh=F,2*F,0,2*F
    for j in range(3*x,0,-1):
        bl=((bl+al//j)<<16)//j
        bh=(((bh+(ah+j-1)//j)<<16)+j-1)//j
        al=F+(al<<16)//j
        ah=F+((ah<<16)+j-1)//j
    l5,u5=logpart(5,F)
    l7,u7=logpart(7,F)
    # exp(-x) < 2^(-x). For x=65536 use exp(-x)<2^(-5*x/4).
    assert (5*x)//4>F.bit_length()
    lo=bl*F//ah-32*(u5+u7)-1
    hi=(bh*F+al-1)//al-32*(l5+l7)
    return lo,hi,F

def certify():
    lo,hi,F=enclose()
    assert 0<lo<hi<F
    A,B,C,D=0,1,1,1
    limit=10**10000
    # Bracket the whole interval by adjacent Farey fractions.
    left=B*lo-A*F
    right=C*F-D*lo
    while B+D<=limit:
        if left>right:
            j=min((left-1)//right,(limit-B)//D)
            A+=j*C
            B+=j*D
            left-=j*right
        elif right>left:
            j=min((right-1)//left,(limit-D)//B)
            C+=j*A
            D+=j*B
            right-=j*left
        else:
            raise ArithmeticError("endpoint has a small denominator")
    assert B*C-A*D==1 and B+D>limit
    assert A*F<B*lo and C*F>D*hi
    print("width numerator bits",(hi-lo).bit_length(),"scale bits",F.bit_length()-1)
    print("Farey denominator sum bits",(B+D).bit_length())
    for t in [A,B,C,D]:
        print(sha256(hex(t).encode("ascii")).hexdigest())
    print("Poisson interval excludes all denominators through 10^10000.")

if __name__=="__main__":
    certify()
