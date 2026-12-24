"""Rigorous denominator exclusion using only Python integer arithmetic."""
from hashlib import sha256

def ceildiv(x,y):
    return -((-x)//y)

def enclose(n,bits):
    assert n>=4 and n&(n-1)==0
    F=1<<bits
    al=au=il=iu=F
    bl=bu=sl=su=0
    for j in range(1,4*n+1):
        z=n*n
        y=j*j
        bl=(j*bl+al)*z//(j*y)
        bu=ceildiv((j*bu+au)*z,j*y)
        al=al*z//y
        au=ceildiv(au*z,y)
        il+=al
        iu+=au
        sl+=bl
        su+=bu
    # Tails bounded by the last term since both ratios are below 1/2.
    iu+=au
    su+=bu
    # K0(2n)<exp(-2n)<2^(-2n), with I0 and S0 scaled by F.
    low=(sl-ceildiv(F,1<<(2*n)))*F//iu
    high=ceildiv(su*F,il)
    # log(2) = 2 sum (1/3)^(2j+1)/(2j+1).
    j=acc=0
    term=F//3
    while term:
        acc+=term//(2*j+1)
        term//=9
        j+=1
    power=n.bit_length()-1
    return low-2*power*(acc+j+2),high-2*power*acc,F

def exclude(lo,hi,F,target):
    assert 0<lo<hi<F
    x,y=lo+hi,2*F
    a,b,c,d=0,1,1,0
    steps=0
    while y:
        q,r=divmod(x,y)
        a,b,c,d=c,d,a+q*c,b+q*d
        x,y=y,r
        steps+=1
        if b+d>target:
            assert abs(a*d-b*c)==1
            if a*d>b*c:
                a,b,c,d=c,d,a,b
            assert a*F<b*lo and hi*d<c*F
            return a,b,c,d,steps
    raise ArithmeticError("increase enclosure precision")

if __name__=="__main__":
    lo,hi,F=enclose(16384,73000)
    a,b,c,d,steps=exclude(lo,hi,F,10**10000)
    print("width numerator bits",(hi-lo).bit_length(),"scale bits",F.bit_length()-1)
    print("convergents",steps,"b+d bits",(b+d).bit_length())
    for label,t in zip("abcd",(a,b,c,d)):
        print(label,sha256(hex(t).encode("ascii")).hexdigest())
    print("Every rational in the enclosure has denominator > 10^10000.")

