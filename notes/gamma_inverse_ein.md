# An inverse function with real radius exp(-gamma)

Define
\[
 F(x)=\operatorname{Ein}(x)=\sum_{k\ge1}
 \frac{(-1)^{k-1}x^k}{k\,k!},\qquad
 \chi(x)=xe^{-F(x)},\qquad G=\chi^{\langle-1\rangle}.
\]
The inverse is taken at zero. On the positive ray
\(\chi(x)=e^{-\gamma-E_1(x)}\), and
\(\chi'(x)=\exp(-x-F(x))\) everywhere. Thus G has a real
singularity at \(R=e^{-\gamma}\) and extends analytically along
the interval from zero up to R. The identity
\(zG'=G e^G\) and \(G'(0)=1\) imply strictly positive
rational coefficients by induction. Pringsheim's theorem
therefore gives exactly R for its complex Taylor radius.

## Odd primes

For each odd p the p-adic radii of both series equal
\[
 p^{-(2p-1)/(p(p-1))}.
\]
More precisely, if H is either series, then for \(l\ge1\)
\[
 v_p([z^{lp+1}]H)=-2l-v_p(l!).
\]
For G use Lagrange inversion
\([z^n]G=[x^{n-1}]\exp(nF(x))/n\). For \(\chi\) use
the same coefficient with parameter -1 and no divisor.
For \(n=lp+1\) the parameter is a p-unit in either case.
In the exponential expansion a partition with multiplicities
\(m_k\) has denominator cost
\[
 \sum_k m_k v_p(k\,k!)+v_p\left(\prod_k m_k!\right).
\]
The maximum is unique at \(m_p=l\). To see this, replace
m parts of size \(ph,\ h>1\), by mh parts of size p.
The first group costs \(m(h+v_p(h!)+1+v_p(h))+v_p(m!)\).
The replacement costs \(2mh+v_p((mh)!)\), strictly more
since \((mh)!/(h!^m m!)\) is integral and
\(h>1+v_p(h)\). Merging with existing parts of size p
cannot lower the new cost. All parts of sizes prime to p
have combined size \(bp\) for some b, and their total cost
is at most \(bp/(p-1)<2b\) if b is positive, by Legendre's
formula. This proves uniqueness and the valuation formula.

For arbitrary n each size k contributes at most
\(m_k(k/(p-1)+v_p(k))\), and \(v_p(k)\le k/p\).
The bound for the inverse also follows since the positive
p-valuation of n in its exponential parameters covers the
single division by n whenever \(n>1\). These bounds with the
exact subsequence prove the claimed radii.

## The prime two

In \(\mathbb Z_2[[x]]\) the two scaled series satisfy
\[
 \chi(2x)/2\equiv\sum_{j\ge1} x^{2^j-1},\qquad
 G(2x)/2\equiv x/(1+x^2)\pmod2 .
\]
In particular both radii are \(1/2\).

Let \(C=1+yC^2\) be the Catalan series with constant one.
Lagrange inversion gives
\(\log C(y)=\sum_{j\ge1}\binom{2j}j y^j/(2j)\).
The odd coefficients of \(-F(2x)\) are in \(2\mathbb Z_2\)
by Legendre's formula. At even degree \(2j\) its coefficient
equals that of \(\log C(x^2)\) times \(1/((2j-1)!!)^2\).
Write \(d=v_2(j)\). The log coefficient has valuation
\(s_2(j)-1-d\ge-d\), where \(s_2\) denotes binary digit sum.
For \(d\le1\) every odd square is 1 modulo eight. For
\(d\ge2\), the product of the odd numbers up to \(2j-1\)
is a product of complete unit systems modulo \(2^{d+1}\),
each of which has square one by pairing inverses. Hence the
difference of the two series has coefficients in \(2\mathbb Z_2\).
Exponentiating a series in \(2x\mathbb Z_2[[x]]\) gives
one modulo two since \(v_2(2^k/k!)\ge1\) for \(k>0\).
Thus \(\chi(2x)/2\equiv x C(x^2)\). Modulo two this last
series H satisfies \(H=x(1+H^2)\), giving both identities.

[Exact checks](gamma_inverse_ein.py) cover coefficients through
degree 130. The finite-place radii determine growth of rational
coefficients. An arithmetic constraint on the logarithm of
the real radius is still needed to decide irrationality.

## Least common denominator for the inverse

Let \(D_N\) clear the reduced denominators through degree \(N+1\)
of G, minimally. With \(l_p=\lfloor N/p\rfloor\), one has
\[
 D_N=2^{2\lfloor N/2\rfloor}
 \prod_{p>2}p^{2l_p+v_p(l_p!)} .
\]
The binary factor follows from the odd coefficients of the
reduced scaled inverse. For an odd prime use the replacement
argument for an arbitrary partition of size at most N. After
all multiples are replaced there are a parts of size p and a
remaining size \(bp+r\) with \(0\le r<p\). The remaining cost
is strictly below \((bp+r)/(p-1)\) for positive size. This is
at most \(2b+1\), so the integral cost is at most \(2b\).
Since \(a+b\le l_p\), the maximum is attained at size
\(pl_p\) as claimed.

Equivalently,
\[
 \log D_N=2\log(N!)-N\left(\log 2+
 \sum_{p>2}\frac{\log p}{p(p-1)}\right)+o(N).
\]
Indeed \(v_p(N!)=l_p+v_p(l_p!)\). For odd primes divide the
deficit \(v_p(l_p!)\) by N and use dominated convergence with
majorant \(1/(p(p-1))\) before weighting by \(\log p\).

## A compact positive moment representation

Put \(X=e^\gamma\) and \(a_n=[z^n]G\). There is a continuous
strictly increasing function \(D:[0,X]\to[0,1]\), with
\(D(0)=0,\ D(X)=1\), such that for every \(n\ge1\)
\[
 a_n=\int_0^X y^{n-1}D(y)\,dy,\qquad
 n a_n=X^n-\int_0^X y^n\,dD(y).
\]
In particular \(n a_n/X^n\to1\) by dominated convergence.

For the analytic continuation fix \(0<\theta<\pi\) and
move on the ray \(z=\exp(\tau+i\theta)\) from small modulus.
Write \(w=G(z)=u+iv\). The equation \(dw/d\tau=w e^w\)
keeps \(0<v<\pi\), by uniqueness at zero imaginary part and
by the strictly negative vertical velocity at \(v=\pi\).
In this strip the principal branch gives
\[
 E_1(w)=e^{-w}H(w)=-\gamma-\tau-i\theta,\qquad
 H(w)=\int_0^\infty\frac{e^{-t}}{w+t}\,dt.
\]
The identity holds at small z by the defining inverse and
continues along the ray. Escape to positive real infinity
in finite time is impossible since \(E_1(w)\to0\) there.
For \(u\le0\) the velocity is bounded. This proves continuation
along each ray, holomorphic on the upper half-plane by analytic
dependence on the starting point. Reflection and the real
inverse cover the real axis below R, since \(\chi\) increases
from minus infinity to R there in the real input coordinate.

For fixed \(\tau>-\gamma\), let \(\theta\downarrow0\).
The values w stay in a compact set away from zero. To exclude
escape to the left use
\(E_1(u+iv)=e^{-u-iv}(1/(u+iv)+O(u^{-2}))\) uniformly as
\(u\to-\infty,\ 0<v\le\pi\), obtained by integrating
\(E_1'=-e^{-w}/w\) horizontally from \(-1+iv\).
On the lower boundary of the strip \(E_1\) is positive for
positive real arguments, and has imaginary part \(-\pi\)
on the negative real axis approached from above. At \(v=\pi\)
its imaginary part is positive by the integral for H.
Every cluster point is therefore interior. They are isolated
by the nonzero derivative, so connectedness of the cluster
set yields one limit \(w(\tau)\). It varies analytically by
local inversion, with \(E_1(w(\tau))=-(\tau+\gamma)\).

Put \(s=\tau+\gamma>0\). Then
\[
 \frac{dv}{d\tau}=-\frac{\Im(wH(w))}{s}<0
\]
since \(\Im(w/(w+t))=vt/|w+t|^2\). As s decreases to zero,
w must escape to the right because H has strictly negative
imaginary part inside the strip and the boundary values exclude
a finite zero. As s grows to infinity, w escapes to the left
(the real part of \(E_1\) tends to positive infinity at zero).
The horizontal asymptotics on both ends give limiting imaginary
parts \(\pi\) and 0 respectively, by the negative real sign
of \(E_1\).

Finally \(\Im G\) is bounded and harmonic. Its Poisson integral
representation in the upper half-plane implies
\[
 G(z)=\frac1\pi\int_R^\infty
 v(\log t)\left(\frac1{t-z}-\frac1t\right)\,dt .
\]
The imaginary parts agree, and the real integration constant
is fixed by \(G(0)=0\). Expand in z and take \(D(y)=v(-\log y)/\pi\).
Integration by parts gives the second identity.

## Two-sided rational comparisons

Write \(b_j=j a_j\) for \(j\ge1\), \(b_0=0\).
The a sequence is strictly log convex by the integral against
\(D(y)\,dy\). In the other direction,
\[
 b_{j+1}-X b_j=\int_0^X y^j(X-y)\,dD(y)>0,\qquad
 b_j X^2-2b_{j+1}X+b_{j+2}=-\int_0^X y^j(X-y)^2\,dD(y)<0 .
\]
Thus b is strictly log concave. For each positive j we have
\[
 \frac{a_{j+1}}{a_j}<X<\frac{b_{j+1}}{b_j},
 \qquad
 \frac{b_{j+1}-\sqrt{b_{j+1}^2-b_j b_{j+2}}}{b_j}<X .
\]
Both ratio bounds converge monotonically to X. For positive
rational candidates all three comparisons reduce to integer
arithmetic by clearing denominators and checking signs before
squaring. In particular X is the unique real number s for
which all the quadratics \(b_js^2-2b_{j+1}s+b_{j+2}\)
are nonpositive, since their vertices converge to X and their
half-widths go to zero. This gives a test for proposed values
of \(e^\gamma\) without any prior estimate for gamma.

## A positive logarithmic functional

There is a finite positive measure \(\nu\) of mass \(\gamma\)
on \((0,1)\) satisfying
\[
 \log b_j=j\gamma-\int t^{j-1}\,d\nu(t).
\]
To construct it, let Y have distribution D and let
\(T_l=\prod_{i=1}^l Y_i/X\) where the notation means the
product of l independent normalized copies \(Y_i/X\).
Sum the measures \(\mathbb E[T_l\,1_{T_l\in dt}]/l\) over l.
Indeed \(\log(b_j/X^j)=\log(1-\mathbb E[(Y/X)^j])\), and
at \(j=1\) the series has sum \(\gamma\) after changing sign
because \(b_1=1\). Thus for any integer polynomial P one has
\[
 \log\prod_{j\ge1} b_j^{[t^{j-1}]P}
 =(P(1)+P'(1))\gamma-\int P\,d\nu .
\]
For \(P=T_n(2t-1)\) with \(T_n\) the usual Chebyshev polynomial
of the first kind (unrelated to the random products), denote
the rational product by \(R_n\). Then
\[
 \frac{\log R_n}{2n^2+2}<\gamma<
 \frac{\log R_n}{2n^2}.
\]
The absolute integral is strictly below \(\gamma\) by full
support. The constants \(\pm1\) in the error estimate are
optimal at the level of the uniform norm method in the
following sense. Among real polynomials of degree at most n
and sup norm at most one, \(P(1)+P'(1)\le1+2n^2\) by the
Markov inequality on the interval. Equality holds here.

The function D is smooth on the open interval by the local
inversion above and continuous at both endpoints. Thus its
probability law is absolutely continuous, and so are the laws
of the products, by conditioning on all but one factor.
The finite measure \(\nu\) is absolutely continuous as well.
Changing variables \(2t-1=\cos\phi\) and applying the
Riemann–Lebesgue lemma now gives
\[
 \log R_n=(2n^2+1)\gamma+o(1).
\]
In particular the fractional parts of the logarithms are
equidistributed if gamma is irrational by Weyl's polynomial
theorem. For rational gamma their distance to a fixed finite
grid goes to zero. This equivalence does not give an independent
distribution estimate for the rational products.

## Exact binary valuations and the cost of the logarithmic test

For every \(n\ge1\),
\[
 v_2(a_n)=1-n+v_2(n),\qquad v_2(b_n)=1-n+2v_2(n).
\]
Odd n were settled by the scaled series. Take \(r=v_2(n)>0\)
and split \(F(2x)=V(x^2)+U(x)\) into even and odd parts.
By Lagrange inversion the scaled coefficient is
\[
 2^{n-1}a_n=[x^{n-1}]e^{nV(x^2)}\sinh(nU(x))/n .
\]
Modulo \(2^{r+1}\) we may replace the last factor by U since
U is divisible by two and every term of odd order \(l\ge3\)
has valuation at least \((l-1)r+1\).
The first factor may be replaced by \(C(x^2)^{-n}\) since
\(V(y)+\log C(y)\in 2y\mathbb Z_2[[y]]\).

For odd \(1\le k\le n-1\) the coefficient of U has valuation
\(s_2(k)\ge v_2(k+1)=t\). At \(m=(n-1-k)/2\) use
\[
 [y^m]C(y)^{-n}=(-1)^m\frac n{n-m}\binom{n-m}m .
\]
If \(t<r\), then \(v_2(n-m)=t-1\), so the product vanishes
modulo \(2^{r+1}\). For \(t\ge r\) only \(k=2^r-1\) can
contribute. Writing \(n=2^r(2u+1)\), this gives \(m=2^r u\).
By Frobenius the remaining Catalan coefficient modulo two is
\([y^u]C(y)^{-(2u+1)}=(-1)^u(2u+1)\) modulo two. This proves
the identities.

Let \(P=T_n(2t-1)=\sum c_i t^i\). Its coefficients alternate
with sign \((-1)^{n-i}\) since its roots are positive. Hence
\[
 v_2(R_n)=-2n^2+2(-1)^{n-1}
 \sum_{i\ \mathrm{odd}} |c_i|v_2(i+1).
\]
The odd coefficient mass is \((T_n(3)-(-1)^n)/2\) by
evaluating at 1 and -1. Therefore the logarithmic height
of \(R_n\) grows at least as fast as \((3+\sqrt8)^n\)
up to a constant, even after reduction. The analytic gain
of order \(n^2\) in the logarithm comes with an exponential
height cost.

## Spaced products

Let \(M\) be even and replace \(T_n(2t-1)\) by
\(T_n(2t^M-1)\). Then the exponent of 2 in the product
\(R_{n,M}=\prod_i b_{Mi+1}^{c_i}\) is exactly \(-2Mn^2\).
For each odd prime divisor p of M it also satisfies
\[
 v_p(R_{n,M})=-4Mn^2/p-\sum_i c_i v_p((Mi/p)!).
\]
This follows directly from the coefficient formulas since
\(Mi+1\) is a p-unit. For instance \(M=2p,\ p>2n\)
gives \(v_p=-8n^2\) with no correction. For fixed M the same
measure argument gives \(\log R_{n,M}=(1+2Mn^2)\gamma+o(1)\).
This removes the exponential binary cost but does not control
the primes outside the chosen set.

More generally, let \(n=lp+r+1\) with \(0\le r\le p-2\).
Then
\[
 p^{2l}l!\, b_n\equiv (-n)^l b_{r+1}\pmod p .
\]
Indeed the remaining parts prime to p in a partition with
total remaining size \(dp+r\), \(d>0\), have cost strictly
below \((dp+r)/(p-1)\le2d\) since \(r\le p-2\).
After the replacement argument only terms with l parts of
size p survive. Each contributes the coefficient
\([x^p]F=1/(p\,p!)\), and \(p^2[x^p]F\equiv-1\).
The degree r residual factor is \([x^r]e^{nF}\equiv b_{r+1}\)
by Lagrange inversion.

## Exponential valuation growth for every fixed odd prime

For every positive integer step M and every odd prime p,
\[
 \limsup_{n\to\infty} |v_p(R_{n,M})|^{1/n}=3+\sqrt8 .
\]
The same limsup holds separately for the positive and negative
parts. This includes primes not dividing the step.

Write \(u_i=v_p(b_{Mi+1})\). The integer series
\(V(z)=\sum_{i\ge0}u_i z^i\) has radius one. Indeed the
denominator bound above and the exponential real size give
\(u_i=O_M(i\log(i+2))\), while
\[
 u_{pj}=-2Mj-v_p((Mj)!)
\]
grows in absolute value. This subsequence has a nonrational
generating function. Its first differences have size
\(O_M(\log(j+2))\) and are unbounded by taking \(j+1=p^a\).
A rational series with such a logarithmic coefficient bound
would have bounded coefficients. Its poles on the unit circle
must be simple by the radial bound
\(O((1-r)^{-1}\log(2/(1-r)))\), and there are no inner poles.
Since arithmetic subsequences preserve rationality, V is
nonrational. The [Pólya–Carlson theorem](https://pure.mpg.de/pubman/item/item_3362941_5/component/file_3400691/MPIM-Preprint_2021-40.pdf#page=10)
gives the unit circle as a natural boundary.

By the generating function of the Chebyshev polynomials,
\[
 \sum_{n\ge0}v_p(R_{n,M})t^n
 =\frac{1-t}{2(1+t)}V\left(\frac{4t}{(1+t)^2}\right)
\]
because \(u_0=0\). The argument lies inside the disk for
\(|t|<3-\sqrt8\), and at \(t=-(3-\sqrt8)\) reaches -1
with nonzero derivative. The prefactor is nonzero there.
Local inversion rules out continuation, giving the limsup.
The positive radius point is regular, so by Pringsheim neither
sign part can have a strictly larger radius than the other.
This proves both one-sided assertions.

## Large valuations in short intervals when p divides M

Fix an odd prime divisor p of M and \(1/2<\alpha<1\).
In each sufficiently large interval \([N,N+N^\alpha]\)
there are consecutive orders n with opposite valuation signs
and
\[
 |v_p(R_{n,M})|\gg_{p,M,\alpha}
 (\log n)(3+\sqrt8)^n/\sqrt n .
\]
Here are the details. Write \(d=M/p,\ C_i=|c_i|,\ C_*=\max C_i\).
For \(P=p^j\) put \(S_P=\sum_i c_i\lfloor di/P\rfloor\).
The valuation is \(-4dn^2-\sum_{P\le dn} S_P\).
The explicit Chebyshev coefficients satisfy
\[
 C_i=\frac{n}{n+i}\binom{n+i}{2i}4^i,\quad
 C_{i+1}/C_i=\frac{4(n^2-i^2)}{(2i+2)(2i+1)}.
\]
They are unimodal, with mode \(n/\sqrt2+O(1)\) and
\(C_*\asymp (3+\sqrt8)^n/\sqrt n\) by Stirling.
The total outside \(|i-n/\sqrt2|\le \sqrt n\log n\)
is \(O_B(C_* n^{-B})\) for any B, by multiplying the ratios
(the logarithmic slope of the ratio near the mode is
negative of order \(1/n\)).

Uniformly \(S_P=O_d(C_*)\). Indeed the linear part gives
\(2dn^2/P\), and the alternating partial sums of \(\{di/P\}\)
are \(O(d+1)\). Two periods cancel since P is odd, and the
variation in a period is at most \(2d\). Apply partial summation.
For \(P\le\sqrt n/\log^2 n\) even the sum of the absolute
values of all these \(S_P\) is \(o(C_*)\). Expand the fractional
part in a finite Fourier series, with coefficients bounded by
one. Each frequency contributes a value of
\(T_n(2e^{i\theta}-1)\) at distance at least \(\pi/P\) from
angle \(\pi\). Its modulus is bounded by
\((3+\sqrt8)^n\exp(-c n/P^2)\). Indeed the larger modulus
\(\rho\) of the two Joukowski preimages satisfies
\(\rho+1/\rho=2+4|\sin(\theta/2)|\), giving the bound by
Taylor expansion at \(\pi\) and compactness elsewhere.

Choose \(1/2<\beta<\alpha\), \(J=\lfloor\beta\log_p N\rfloor\).
Choose a multiple m of \(p^J\) not divisible by \(p^{J+1}\)
so that the integer nearest \(\sqrt2 m\) and the next integer
lie in the target interval. Both have mode \(m+O(1)\).
For \(\sqrt n\log^2 n<P\le p^J\), the floor function is
constant across the central window except for a unit jump
at m. Thus
\[
 S_P=(-1)^{n-m} C_*(1/2+o(1)).
\]
Indeed the constant part contributes only \(O_d(n)\) since
\(\sum c_i=1\). The alternating sum of the tail starting at
m equals half its first term up to \(o(C_*)\). To see this,
twice that sum minus its first term is an alternating sum
of differences. Its size is bounded by a first difference
and the sum of absolute second differences. In the central
window these are \(O(C_*\log n/\sqrt n)\) and individually
\(O(C_*\log^2 n/n)\) respectively by the ratio formula, and
the remaining tail is negligible.

For larger P the same step occurs through \(p^{J+v_p(d)}\).
Thereafter the distance of \(dm\) to the nearest multiple
of P is at least \(p^{J+v_p(d)}\), so the central window has
no jump. The transition region around \(\sqrt n\) contains
only \(O(\log\log n)\) powers. Thus the
\((\beta-1/2)\log_p n+O(\log\log n)\) coherent terms dominate
with opposite signs at the two orders, proving the assertion.

The [integer checks](gamma_inverse_peaks.py) use five adjacent
pairs for steps 6, 10, 14 and 30.

## A denominator bound at every order

The reduced denominator of \(b_{n+1}/b_n\) is divisible by
\(n^2\), and even by the cube of the odd part of n.
For \(2\mid n\) its binary exponent is \(1+2v_2(n)\).
For an odd prime divisor p put \(l=n/p,\ a=v_p(n)\).
From the expansion of \((n-1)!b_n\) into partitions of \(n-1\)
each term is an integer times a product of factors \(\pm n/k\)
over the parts of sizes k. This follows from the integer
multinomial count of partitions into unordered sets of these
sizes. The total valuation loss in those factors is at most
\(\lfloor(n-1)/p^{a+1}\rfloor\), since
\(\max(v_p(k)-a,0)\le k/p^{a+1}\). Consequently
\[
 v_p(b_n)-v_p(b_{n+1})
 \ge l+a-\lfloor(l-1)/p^a\rfloor .
\]
Indeed \(v_p((n-1)!)=l+v_p(l!)-a\). The bound is at least
\(3a\) for \(l\ge2a\) since it is nondecreasing in l and
\(p^a>2a\). The exceptions with \(l<2a\) have \(n=p\) or
\(n=9\), since \(p^{a-1}\mid l\). For these prime powers
every factor \(n/k\) has positive valuation, supplying the
one extra power needed. This proves the bound.

The ratio error has a matching real asymptotic
\[
 b_{n+1}/b_n-X\sim X/(n\log^2 n).
\]
Indeed set \(s=-\log(y/X)\) and use the boundary curve w above.
At \(s\downarrow0\) one has \(u\sim\log(1/s)\) by the
asymptotics of \(E_1\). Since \(v\to\pi\),
\[
 \Im(wH(w))=\int_0^\infty \frac{vt e^{-t}}{|w+t|^2}dt
 \sim\pi/u^2
\]
by dominated convergence. Thus the law of s under dD has
density \(f(s)\sim1/(s\log^2(1/s))\) at zero. The ratio
error divided by X is
\[
 \frac{\int_0^\infty e^{-ns}(1-e^{-s})f(s)\,ds}
 {1-\int_0^\infty e^{-ns}f(s)\,ds}.
\]
The denominator tends to one. In the numerator the range above
\(1/\sqrt n\) is exponentially small. On the complementary
range put \(u=ns\), then multiply by \(n\log^2 n\) and apply
dominated convergence with majorant a constant times \(e^{-u}\).
This proves the assertion. Thus even the reduced denominator
times the actual error diverges at every order. The lower
ratio \(a_{n+1}/a_n\) has error asymptotic to \(X/n\) and
denominator divisible by \(n\) times the odd part of n, since
it is \(n/(n+1)\) times the upper ratio.

## Linear differential equations for rational expressions in G

Write \(U=G,\ V=e^G\). These are algebraically independent
over \(\mathbb C(z)\). Indeed in the inverse coordinate \(x=G\),
the functions \(x,e^x\) are independent by growth. If
\(z=\chi(x)\) were algebraic over their field, taking the norm
of z in a finite extension of degree m would give a rational
function of \(x,Y=e^x\) with logarithmic derivative \(m/(xY)\).
But the derivation \(\partial_x+Y\partial_Y\) preserves the
order filtration at \(Y=0\), so a rational logarithmic derivative
is regular there. This contradiction proves independence.

Every element of \(\mathbb C(z,U,V)\) satisfying a nontrivial
homogeneous linear differential equation over \(\mathbb C(z)\)
lies in \(\mathbb C(z)\). In fact the Euler derivative is
\[
 z\partial_z+UV\partial_U+UV^2\partial_V.
\]
Expand a rational expression in descending powers of V over
\(\mathbb C(z,U)\), with highest term \(A(U)V^k\). The
coefficient at the next higher degree after differentiation is
\(U(\partial_U+k)A\). For \(k\ne0\) this is nonzero and cannot
be constant in U. Indeed a rational logarithmic derivative
cannot be a nonzero constant, and
\((\partial_U+k)A=c/U\) with nonzero c is excluded at zero
by pole orders. If \(k=0\) and A is constant in U, subtract
that element of \(\mathbb C(z)\) first. Unless the expression
has disappeared, the top V degree now increases strictly
at every step, proving linear independence of the iterates.
This excludes linear differential reductions within this field.

## Persistence of the local radius under regular rational expressions

Take \(P\in\mathbb Q(z,U,V)\) regular at \((0,0,1)\) and
depending nontrivially on U or V. For all sufficiently large
primes p the radius of \(P(z,G(z),e^{G(z)})\) equals that of G.

Write \(c=1/(p-1)\), \(r=c+1/p\), and take \(\lambda,\pi\)
in a finite extension with valuations r and c respectively.
Then
\[
 G(\lambda t)=\lambda t(1+\pi L(t))
\]
with integral L whose reduction has nonzero coefficients
precisely at \(p^j,\ j\ge1\). Indeed the contribution of
\(m_k>0\) parts of size k to the scaled valuation after
removing the first \(\lambda t\) is bounded below by
\[
 m_k\left(\frac{k}p-v_p(k)+\frac{s_p(k)-1}{p-1}\right)
 +\frac{s_p(m_k)}{p-1},
\]
by Legendre's formula. The integer parameter in Lagrange
inversion only increases the total valuation. Equality at
the minimum c requires only parts of size p and a power of
p for their multiplicity, and the earlier exact valuation
proves attainment.

Write \(P(z,z+h,e^{z+h})=\sum A_{ij}z^i h^j\). Some \(j>0\)
occurs by transcendence of the exponential over rational
functions. For large p,
\(v_p(A_{ij})\ge-(i+j)c\), by expansion of the exponential
and inversion of the unit denominator. Subtract the \(j=0\)
series, which converges on a strictly larger disk. The
remaining terms after substitution have valuations bounded
below by
\[
 (i+j)r+jc+v_p(A_{ij})\ge (i+j)/p+jc .
\]
For large p there is a unique minimizing pair for the first
expression. Indeed any fixed nonzero pair supplies a bound
\(O(1/p)\), leaving only bounded i,j. Their nonzero coefficients
are p-units, and equality of the weights forces equality of
\(i+j\) modulo p, then of both indices.

After division by the corresponding scalar, the reduction
is \(t^{i+j}\overline L(t)^j\). This is nonpolynomial for
\(1\le j<p\) since the coefficient of degree \(jp^a\) in the
power comes solely from j copies of degree \(p^a\), by digit
sums. The scaled series converges on the open unit disk and
its coefficients fail to tend to zero. This gives the claimed
radius, even after adding back the series of larger radius.

## Global denominator growth for the same expressions

Let \(H(z)=P(z,G(z),e^{G(z)})\) as in the last section,
and let \(D_N(H)\) be its least common denominator through
degree N. Then
\[
 \log D_N(H)=2N\log N+O_P(N).
\]
In fact above a fixed prime threshold the sum of absolute
differences from the denominator exponents of G, weighted
by \(\log p\), is \(o(N)\).

Expand \(P(z,u,e^u)=\sum c_{ij}z^iu^j\). For all large
primes \(j!c_{ij}\) is integral at p by the divided power
product rule and inversion at a unit. Take \(q\) minimal with
\(c_{ij}\ne0,\ i+j=q,\ j>0\). For \(p>2q+2\) sufficiently
large, every integer \(l\ge1\) satisfies
\[
 p^{2l}l![z^{lp+q}]H\equiv
 (-1)^l\sum_{j=1}^q c_{q-j,j}j^l\pmod p .
\]
Here and below take p large enough for all the asserted
integrality properties.

Indeed a product term uses j positive degrees
\(n_s=p l_s+r_s\), \(1\le r_s\le p\). Put \(b=\sum l_s\).
The G coefficients have total denominator cost at most
\(2b+v_p(b!)\), while the extra cost is at most \(v_p(j!)\).
If \(b<l\) then \(j\le (l-b)p+q\), so
\(v_p(j!)<2(l-b)\). Such terms disappear. If \(b=l\),
then \(i+\sum r_s=q\), forcing \(i+j=q\) and all \(r_s=1\)
by minimality. Use the exact leading congruence on G and
sum the multinomial coefficients to get the formula. Terms
with \(j=0\) were integral from the start.

For arbitrary coefficient degree \(1\le n\le N\) take instead
\(l=\lfloor(n-1)/p\rfloor\). The same estimate with
\(j\le(l-b)p+p\) gives \(v_p(j!)\le2(l-b)\) for \(b<l\)
and \(p\ge5\). For \(b=l,\ j=p\) the extra factorial could
cost one. Thus the upper bound is the G cost plus one, with
the extra unit possible only at a degree divisible by p.
At the level of the prefix that extra unit is absorbed by
the next degree unless \(p\mid N\).

Let \(l_*=\lfloor(N-q)/p\rfloor\). Modulo every sufficiently
large p, the power sum in the formula cannot vanish at q
consecutive indices by the Vandermonde determinant on
\(1,\ldots,q\). Thus the loss from the G cost is at most
\(2(q+1)+O_q(\log N/\log p)\), by looking back q indices
or using the trivial bound for small \(l_*\). Summing gives
an \(O_P(N)\) error. The finitely many small primes contribute
at most \(O_P(N)\) by positive local convergence radius.

To prove the sharper comparison fix l positive. For each
fixed positive a, by the same expansion one has for large p
\[
 p^{2l}l![z^{lp+a}]H\equiv(-1)^l[z^a]
 \left[(u\partial_u)^l P(z,G(u),e^{G(u)})\right]_{u=z}\pmod p.
\]
Indeed all surviving degrees \(r_s\le a\) are below p.
Each normalized G coefficient contributes
\((-r_s)^{l_s}a_{r_s}\) by the earlier congruence for b.
The multinomial sum gives the power of \(-\sum r_s\).
The right-hand series before reduction is nonzero. Its
derivative operator on the rational field is
\(UV\partial_U+UV^2\partial_V\) with z held fixed. Independence
and the leading V-degree argument above show that no positive
iterate kills P. Choose one a with nonzero coefficient.
For \(p\) with \(\lfloor(N-1)/p\rfloor=l\) the full G cost
is therefore attained unless \(lp+a>N\), excluding only
\(O_a(1)\) integers p. Upper excesses occur only for divisors
of N. Treat any fixed finite number of l this way. Beyond
those bands the weighted loss is \(O_P(N/L)\) for indices
larger than L by the previous per-prime bound and the prime
number theorem with L fixed. Let L grow after taking the
limit in N.

## Moving the real singularity to 1

For real \(1/2\le q\le3/5\) set
\[
 H_q(z)=G(z e^{-qz}),\qquad
 h_n(q)=\sum_{k=1}^n a_k\frac{(-kq)^{n-k}}{(n-k)!}.
\]
Let \(\rho\in(0,4/3)\) solve \(\rho e^{-q\rho}=e^{-\gamma}\).
This root exists and is unique there by monotonicity and
\((4/3)e^{-4/5}>e^{-\gamma}\). We have
\[
 n h_n(q)=\rho^{-n}\left(1-\frac{1+o(1)}{\log n}\right).
\]
In particular \(\lim n h_n(q)=1\) precisely at the unknown
threshold \(q=\gamma\). Below it the sequence tends to infinity,
above it to zero.

Indeed on \(|z|\le4/3\) the argument of \(ze^{-qz}\) in polar
coordinates is \(\theta-q|z|\sin\theta\), strictly increasing
from \(-\pi\) to \(\pi\). The only cut is the positive segment
from \(\rho\) to \(4/3\). The upper boundary imaginary part
divided by \(\pi\) is \(D(e^{qx}/x)\).
Deforming the coefficient contour gives
\[
 h_n(q)=\int_\rho^{4/3}D(e^{qx}/x)\,x^{-n-1}dx
       +O((4/3)^{-n}).
\]
The small circle contribution vanishes because the inverse
grows at most logarithmically at R by the uniform asymptotic
for \(E_1\) in the bounded strip. More explicitly, the inverse
must escape to the right there, since no finite limit on the
closed strip could give \(E_1=0\). The previous density estimate
gives \(1-D(e^{qx}/x)\sim1/\log(1/(x-\rho))\) near the endpoint.
Set \(t=n\log(x/\rho)\). After multiplying the deficit by
\(\log n\), dominated convergence on \(0<t\le\sqrt n\) uses
a constant times \(e^{-t}\), and the rest is negligible.

Suppose \(q=A/B\) in lowest terms. For odd \(p\nmid B\) the
prefix denominator through \(N+1\) has precisely the exponent
of \(D_N\). Indeed a summand with
\(l=\lfloor(k-1)/p\rfloor\) costs at most
\(2l+v_p(l!)+v_p((n-k)!)\). Writing \(L=\lfloor(n-1)/p\rfloor\),
the last cost is at most \(L-l+v_p((L-l)!)\), so \(l<L\)
gives a strict deficit. At \(n=Lp+1\) the sole leading term
is \(a_n\). At 2 with B odd the scaled series
\(H_q(2x)/2\) reduces to \(G(2x)/2\) since \(e^{-2qx}\equiv1\).

At \(p\mid B\) the exponent through degree \(N+1\) is exactly
\[
 N v_p(B)+v_p(N!).
\]
At each index n the term \(k=1\) dominates strictly. For
odd p the cost of \(a_k\) is strictly below \(k-1\) for
\(k>1\) by \(1/(p-1)+1/p<1\). For 2 use
\(-v_2(a_k)=k-1-v_2(k)\). If k is even the bound is strict,
and for odd \(k>1\) the loss from \((n-k)!\) compared with
\((n-1)!\) is strict. Thus the real threshold creates no
exception in these local denominator formulas.
