"""Integer checks downstream from the bit counts of the large Bessel certificate."""
from fractions import Fraction as Q

lo = 2*sum(Q(1,(2*i+1)*3**(2*i+1)) for i in range(40))
hi = lo+Q(1,9**40)
H = 33387551
assert H**2 == 1114728561777601
assert Q(1000000036,10**9) < 48168056*lo/H
assert 48168058*hi/H < Q(1000000079,10**9)
for approx in (lo,hi):
    left = int((48168053*approx)**2)+1
    right = int((48168057*approx)**2)
    assert (left,right)==(1114728503684066,1114728688823962)
    assert right-left+1==185139897
assert 48168053*hi < H < 48168057*lo
assert Q(48168056,48168057)>Q(999999979,10**9)
assert Q(48168058,48168053)<Q(1000000104,10**9)
assert (144*(2**24))//25-52-96336316==300396
assert 48168259-1-96336316==-48168058
# ln(10) = 3 ln(2) + 2 atanh(1/9).
ten_hi = 3*hi+2*sum(Q(1,(2*i+1)*9**(2*i+1)) for i in range(20))+Q(1,81**20)
assert 48168057*lo>14500029*ten_hi
print("Derived bounds verified from the recorded bit counts.")
