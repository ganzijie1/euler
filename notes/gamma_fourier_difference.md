# Positive differences of single comparison forms

Use the shared Binet measure and G from gamma_pade_binet.md. Put
\(N=2^k,\ z=-N^2,\ Q_j(u^2)=(-1)^j[w^{2j}]G(w,u)\).
With \(A=(k+1)H_N-kH_{2N}-(k+2)/(4N)\) define
\[
 E_j=\frac{Q_j(z)(\gamma-A)-
 \int (Q_j(z)-Q_j(v))/(v-z)\,d\lambda(v)}{2j+1}.
\]
These are rational linear forms in 1 and gamma by the moment
formula. They equal the integral of \(Q_j(v)/((2j+1)(v-z))\).

Relative to the symmetric comparison measure on the u-axis, the
weight including the reciprocal is
\[
 \frac{k+1+e^{-2\pi|u|}}{2(N^2+u^2)}
 =\int e^{itu}\,d\rho(t).
\]
Here rho is the convolution of the density
\(e^{-N|t|}/(2N)\) with half of the sum of \(k+1\) point
masses at zero and the Cauchy probability law of scale \(2\pi\).
The transform of the comparison measure gives
\[
 \int G(iw,u)e^{itu}d\nu(u)=
 \frac{\operatorname{sech}^2(t/4)}{8(1+w\tanh(t/4))^2}.
\]
Indeed arctan(iw) is i times artanh(w); differentiation near
zero is dominated by exponential decay of the comparison measure.
Taking even coefficients and integrating against rho gives
\[
 E_j=\tfrac18\int X^j(1-X)\,d\rho(t),\quad X=\tanh^2(t/4).
\]
Consequently for every j,h at least one,
\[
 0<\sum_{i=0}^h(-1)^i\binom hi E_{j+i}
 \le\frac{k+2}{16N^2}
 \frac{j^j(h+1)^{h+1}}{(j+h+1)^{j+h+1}}.
\]
This follows by maximizing \(X^j(1-X)^{h+1}\); the measure
has positive density on the entire line.

## Exact cutoff

The coefficient of gamma in \(E_j\) is
\[
 \frac{Q_j(z)}{2j+1}
 =\frac{1}{4N}[w^{2j+1}]\left(\frac{1+w}{1-w}\right)^{2N}
 =\frac1{4N}\sum_{l=1}^{2N}2^l\binom{2N}l\binom{2j}{l-1}.
\]
The first identity follows by differentiating the power; the
second by writing the base as \(1+2w/(1-w)\). In a forward
difference of order h the last binomial becomes
\([x^{l-1}](1+x)^{2j}(2x+x^2)^h\). Thus the signed difference
above has coefficient of sign \((-1)^h\) precisely for
\(0\le h\le 2N-1\), and zero for larger h. At the endpoint
the coefficient is \(-2^{4N-3}/N\).

In particular for \(j=h=2N-1\) the positive form is at most
\((k+2)4^{-h}/(16N^2)\), by \(X(1-X)\le1/4\).
Its gamma coefficient is already integral. If the reduced
denominator of the rational part were \(o(4^h N^2/(k+2))\)
on a subsequence, clearing it would prove irrationality.
This denominator condition has not been proved.

## Sharp endpoint scale

Let \(D_N=\sum_{i=0}^h(-1)^i\binom hi E_{h+i}\) with \(h=2N-1\).
Then
\[
 D_N\sim \frac{\sqrt{2\pi}}{4(4\pi^2+t_*^2)}
 \frac{4^{-h}}{N^2\sqrt h},\qquad
 t_*=4\operatorname{artanh}(1/\sqrt2).
\]
Indeed set \(g(t)=1/(4\pi^2+t^2)\), \(K_N(t)=Ne^{-N|t|}/2\).
The density of \(N^2\rho\) is
\(b_N=(k+1)K_N/2+K_N*g\). On every compact interval away
from zero this converges uniformly to g: the first term decays
exponentially there and the convolution error is at most
\(\|g'\|_\infty/N\). On the whole line \(b_N=O(N(k+1))\).
Using symmetry and \(t(x)=4\operatorname{artanh}\sqrt{x}\)
on the positive half-line gives
\[
 N^2 D_N=\tfrac12\int_0^1 [x(1-x)]^h x^{-1/2} b_N(t(x))\,dx.
\]
Outside any fixed neighborhood of 1/2 the integrable factor
\(x^{-1/2}\) and the global density bound give exponential
negligibility relative to \(4^{-h}/\sqrt h\). Inside, the
normalized beta kernel concentrates at 1/2. Its unnormalized
mass is \(h!^2/(2h+1)!\sim4^{-h}\sqrt{\pi}/(2\sqrt h)\),
giving the stated constant.

Thus with q the reduced denominator of the rational part,
\(qD_N\to0\) along a subsequence **if and only if**
\(q=o(4^hN^2\sqrt h)\) there. This is a criterion for the
cleared forms to tend to zero, not a necessary condition for
irrationality itself.

## Double poles at the endpoint

Write \(D_N=c\gamma-b\) and \(q=\operatorname{denom}(b)\).
For \(2h+1<p\le4h+1\) prime let \(u=4h+1-p\). Then
\[
 p^2 b\equiv\sum_{i=0}^u\binom{2h+1}i\pmod p.
\]
In particular the exponent in q is exactly two unless this
partial sum vanishes, in which case it is at most one.

Put \(F_X=((1+w)/(1-w))^{2X}\), and let P be the polynomial
obtained by applying the signed difference to \(Q_j/(2j+1)\).
By the coefficient formula,
\[
 P(-X^2)=\frac{(-1)^h}{4X}[w^{4h+1}](1-w^2)^h F_X .
\]
In degrees below \(2p\), coefficientwise as polynomials in X,
\(pF_X\equiv4(X-X^p)w^p F_X^{<p}\bmod p\), where the last
factor is truncated below p. Indeed \(F_X=H^{4X}\) for
\(H=((1+w)/(1-w))^{1/2}\), a p-integral series with
\(H-1=w+O(w^2)\) by the square-root recurrence. Expand in
powers of H-1. For \(0\le i<p\),
\(p\binom{4X}{p+i}\equiv4(X-X^p)\binom{4X}i\) by Wilson's
theorem, and \((H-1)^p=w^p\bmod(p,w^{2p})\).

Let \(d=(p-1)/2,\ s=(-1)^d\), and
\(S(-X^2)=[w^u](1-w^2)^h F_X\), even in X since u is even.
Thus \(pP(t)=(st^d-1)S(t)\bmod p\) since h is odd.
Here \(\deg S\le u/2<d\) and \(z^d=s\bmod p\). Hence the
coefficient of \(t^{d-1}\) in \(p(c-P(t))/(t-z)\) is
\(-s S(z)\bmod p\). Only the moment at this degree has a
pole: its p-scaled residue is \(-s\) by von Staudt-Clausen,
and the pairing multiplier reduces to 1. Indeed the indices
of the Bernoulli numbers are at most \(4h<2(p-1)\), all
even and none divisible by p. As cA is p-integral this gives
\(p^2b=S(z)\bmod p\). Finally at X=N the generating function
for S becomes \((1+w)^{2h+1}/(1-w)\), proving the formula.

Let W be the sum of log p over exceptions in this interval.
By the prime number theorem \(\log q\ge4h-2W+o(h)\).
Thus along any successful subsequence the exceptional fraction
by log weight must have lower limit at least
\(1-\log(4)/4=0.653426\ldots\), since \(\log q\le h\log4+o(h)\).
The same holds by count since all log weights are asymptotic
to log h uniformly. Direct checks against b for \(N=1,2,\ldots,64\)
(powers of two only) verified the congruence. Scanning the
partial sums for the thirteen powers of two through 4096 gave
zero exceptions in 3506 tests. This does not bound W asymptotically.

## Separation of starting indices

For fixed \(h=2N-1\) let \(D(j)=\sum_{i=0}^h(-1)^i\binom hi E_{j+i}\)
and write \(D(j)=c\gamma-b_j,\ q_j=\operatorname{denom}(b_j)\).
For sufficiently large N at most one integer j in
\([0.985h,1.015h]\) can satisfy \(q_j D(j)\le1\).

Indeed the coefficient c is unchanged. For \(T=2(j+h)+1\),
\(m=2h+1\), the double-pole calculation works with T in place of
\(4h+1\) whenever \(p>m,\ 0\le T-p<m,\ T<2p-1\). In particular
\[
 p^2 b_j\equiv\sum_{i=0}^{T-p}\binom mi\pmod p.
\]
The beta integral on \([1/2-1/h,1/2+1/h]\), where the rescaled
density is bounded below by a positive constant, gives uniformly
\(\log D(j)\ge-(j+h)\log2-O(\log h)\).

Suppose \(j<l\) both succeed and put \(g=2(l-j)\le0.06h\).
Use primes \(2.04h<p<3.96h\), common to both tests. Their
total log weight is \(1.92h+o(h)\). Each prime not exceptional
at both indices supplies two powers to at least one denominator.
Thus jointly exceptional primes have log weight at least
\((1.92-2.015\log2)h+o(h)>0.52h\) eventually.

Subtract the two partial sums and divide by the unit
\(\binom m{T-p}\). Every jointly exceptional prime annihilates
\[
 R=\sum_{i=1}^g(-1)^i
 \frac{\binom{T-m+i-1}i}{\binom{T+i}i}.
\]
Indeed the successive ratios reduce to \((m-T-i+1)/(T+i)\),
and \(0<T-p+i<m<p\). Over the reals the magnitudes decrease
strictly, so \(-1<R<0\). A common denominator is
\(B=\binom{T+g}g\operatorname{lcm}(1,\ldots,g)\): the ratio
of the first factor to \(\binom{T+i}i\) equals
\(\binom{T+g}{g-i}/\binom gi\), and Legendre's formula gives
at most one carry per prime power up to g in the latter
denominator. Thus the nonzero integer BR is divisible by all
jointly exceptional primes. But by the prime number theorem
and the standard binomial bound,
\[
 \log B\le g\log(e(T+g)/g)+g+o(h)
 \le 0.06h(\log(4.04e/0.06)+1)+o(h)<0.38h.
\]
This contradicts their required log weight. The argument does
not settle an isolated starting index, in particular j=h.

## Triple poles exclude the central interval

For \(0.9h\le j\le1.2h\) we actually have
\(q_jD(j)\to\infty\) uniformly. Put \(T=2(j+h)+1,\ m=2h+1\).
For primes \(p\ge5\) in
\[
 (T+3)/3<p\le\min(m,2j)
\]
we have \(p^3 b_j\equiv N2^{m-p}\pmod p\), so the denominator
exponent is exactly three.

Indeed put \(u=T-2p\), odd with \(0\le m-p\le u<p-3\).
Use the same polynomial P for this starting index, replacing
the extraction degree by T. In the expansion in powers of H-1
only indices \(2p+i,\ 0\le i<p\) can survive scaling by \(p^2\):
\[
 p^2\binom{4X}{2p+i}\equiv
 \tfrac12(4X-4X^p)^2\binom{4X}i\pmod p.
\]
This follows by grouping two complete residue blocks in the
falling factorial and using Wilson's theorem in the denominator.
Since \((H-1)^{2p}=w^{2p}\bmod(p,w^{3p})\), we obtain
\[
 p^2P(t)\equiv-2(1-st^d)^2 S(t),\qquad
 S(-X^2)=X[w^u](1-w^2)^hF_X .
\]
Here \(d=(p-1)/2,\ s=(-1)^d\), and \(\deg S\le(u+1)/2<d\).

Only moments at degrees \(d-1,2d-1\) have poles, with scaled
residues \(-s,-1/2\): the Bernoulli indices are below \(3(p-1)\),
and \(B_{2p}/(2p)\) is p-integral by the power-sum argument in
gamma_dyadic_binet.md since \(p-1\nmid2p\). Pairing preserves
both residues. The harmonic part has at most a simple pole.
As \(z^d=s\bmod p\), the scaled quotient reduces to
\[
 p^2(c-P(t))/(t-z)\equiv
 2S(t)(t^d-s)\sum_{i=0}^{d-1}t^{d-1-i}z^i .
\]
The two relevant coefficients are \(-2sS(z),2S(z)\).
Thus \(p^3 b_j\equiv S(z)\). Finally
\[
 S(z)=N[w^u]\frac{(1+w)^m}{1-w}
 \equiv N\sum_{i=0}^{m-p}\binom{m-p}i=N2^{m-p}\pmod p
\]
by Frobenius and \(m-p\le u<p\), proving nonvanishing.

For \(x=j/h\), the prime number theorem now yields uniformly
\[
 \log q_j/h\ge 6\min(1,x)-2(1+x)+o(1)\ge1.6+o(1).
\]
The integral over the same central interval as in the separation
proof gives \(\log D(j)/h\ge-2.2\log2-o(1)\). Since
\(1.6-2.2\log2>0.075\), even the isolated candidate left by
the separation argument fails for all sufficiently large N.

## All starting indices at the endpoint order

In fact for \(h=2N-1\) and every \(j\ge0\), write
\(m=2h+1,\ T=m+2j\). As T tends to infinity,
\[
 \log(q_jD(j))\ge (1.8-2.5\log2-o(1))T .
\]
This is uniform, including j much smaller or much larger than h.

Take \(T/10<p\le T\) prime, \(a=\lfloor T/p\rfloor\),
\(u=T-ap\). Discard \(u\ge p-a\), costing \(O(\log T)\)
in total log weight since \(1\le a\le9\). For the remaining
primes, assumed larger than 11, set
\[
 S(-X^2)=X^{a-1}[w^u](1-w^2)^hF_X .
\]
The parity of T makes this a polynomial in \(-X^2\) and
\(\deg S\le(u+a-1)/2<d\). Grouping a complete blocks as in
the triple-pole proof gives
\[
 p^a P(t)\equiv-\frac{4^{a-1}}{a!}(1-st^d)^a S(t)\pmod p.
\]
Indeed for indices \(ap+i\), \(0\le i\le u\), the scaled
binomial reduces to \((4X-4X^p)^a\binom{4X}i/a!\); lower
blocks vanish. This uses \(T<p^2\).

In the p-scaled moment functional only indices \(ld-1\),
\(1\le l\le a\), survive, with residues \(-s^l/l\). This uses
\(T-1<(a+1)(p-1)\) and the same power-sum integrality argument
as above. For a monomial \(t^{id+r}\), \(0\le r<d\), applying
this functional to \((t^{id+r}-z^{id+r})/(t-z)\) gives
\(-s^iz^r H_i\) since \(z^d=s\bmod p\). Therefore
\[
 p^{a+1} b_j\equiv\frac{4^{a-1}}{a!\,a}S(z)\pmod p,
\]
using \(\sum_{i=0}^a(-1)^i\binom ai H_i=-1/a\) by integrating
the binomial theorem. The harmonic part has at most a simple pole.

Now discard primes dividing \(\binom Tm\). At every remaining
prime \(m\bmod p\le u\) by the factorial valuation formula.
Hence
\[
 S(z)=N^{a-1}[w^u](1+w)^m/(1-w)
 \equiv N^{a-1}2^{m\bmod p}\ne0\pmod p .
\]
Each such prime supplies exactly \(a+1\ge2\) powers in q.
The total discarded log weight is at most \(T\log2+O(\log T)\)
by \(\binom Tm\le2^T\). The prime number theorem therefore gives
\(\log q_j\ge2(0.9-\log2-o(1))T\).

On \([1/2-1/T,1/2+1/T]\) the rescaled density is uniformly
bounded below: the convolution with g restricted to kernel
arguments in [-1,1] already suffices for all \(N\ge1\).
Thus \(D(j)\gg 2^{-(j+h)}/(TN^2)\), proving the claim as
\(j+h=(T-1)/2\). This rules out clearing these particular
endpoint-order forms for every choice of starting indices.

## Lowering the order

Write \(h=2N-1-r\ge0,\ m=2N+h,\ T=2(j+h)+1,\ U=T+r=m+2j\).
For every \(0\le r\le T/100\) the cleared forms still diverge
uniformly as T grows. Put
\[
 K=[x^r](1+x)^{2j}(2+x)^m .
\]
In fact the coefficient c of gamma satisfies
\(4Nc=(-1)^h K\). To see this, use
\(4Nc=(-1)^h[w^T](1+w)^m/(1-w)^{r+1}\).
Since \(U\ge m\) the sum for this coefficient is
\(\sum_{i=0}^m\binom mi\binom{U-i}r=K\)
(terms past T vanish).

Use \(T/50<p\le T\) with \(a=\lfloor T/p\rfloor,\ u=T-ap<p-a\).
For large T the previous local proof gives
\[
 p^{a+1}b_j\equiv
 \frac{(-1)^{h+1}4^{a-1}N^{a-1}}{a!\,a}
 [w^u](1+w)^m/(1-w)^{r+1}\pmod p .
\]
Only the sign and the final generating function change; c is
p-integral and \(2N<p^2\).

Discard primes dividing \(\binom Um\). Then \(m_0=m\bmod p\)
satisfies \(m_0\le U\bmod p\le u+r\). Since \(r<p\),
Frobenius applied in the coefficient defining K yields
\[
 K\equiv 2^{m-m_0}\sum_{i=0}^{m_0}\binom{m_0}i\binom{U-i}r
 \equiv 2^{m-m_0}[w^u](1+w)^m/(1-w)^{r+1}\pmod p .
\]
Indeed one replaces \(U-i\) by \(u+r-i\) in the binomial
polynomial; the latter is nonnegative and terms with \(i>u\)
vanish. Thus excluding primes dividing K suffices.

The integer \(K/2^{m-r}\) is positive and at most
\(2^r\binom Ur\) by expanding the coefficient. Its logarithm is
at most \(0.01T\log(202e)<0.064T\) (zero when r=0).
The other binomial costs at most \(1.01T\log2\), and the
endpoint exclusions cost \(O(\log T)\) over 49 fixed bands.
Hence the reduced denominator q of the rational part satisfies
\[
 \log q\ge 2(0.98-1.01\log2-0.064-o(1))T .
\]
As \(N=O(T)\), the same central integral lower bound applies,
so \(\log(qD(j))\ge0.08T\) eventually. This also applies if
one clears both rational coefficients, since their common
denominator is a multiple of q.

## Small total degree at any order

For \(T=2(j+h)+1\le0.43N\), uniformly as N grows,
\(\log(qD(j))\ge0.028N\) eventually. Here q is again the
denominator of the rational part before clearing both coefficients.

Take primes \(0.43N<p\le2N\). The polynomial P is p-integral
since all factorials in its definition end by T. Division by
the monic linear factor preserves integrality. The largest
Bernoulli index is \(T-1<p-1\), so the correction contributes
no pole. With \(a=\lfloor N/p\rfloor,\ b=\lfloor2N/p\rfloor\),
the harmonic term has scaled residue \(H_a-k(H_b-H_a)\).
Here \(0\le a\le2,\ a<b\le4\), so these finitely many affine
functions have nonzero values modulo p eventually: after
multiplication by 12 they are nonzero integers of size \(O(k)\).
Consequently each such prime occurs exactly once in q unless
it divides K, in which case it is absent.

By positivity of the series for K, evaluation at \(w=1/10\)
gives
\[
 K\le10^T(11/9)^{2N}(1-1/100)^h\le10^T(11/9)^{2N}.
\]
The prime number theorem gives \(\log q\ge1.57N-\log K+o(N)\).
The central integral bound remains valid even for bounded T
by using radius \(1/(4T)\), giving
\(\log D(j)\ge-(T/2)\log2-O(\log N)\). Thus the lower
limit of the normalized log product is at least
\[
 1.57-0.43\log10-2\log(11/9)-0.215\log2>0.028.
\]

## Joint accounting at arbitrary order

The small-degree exclusion extends to \(T\le N/2\). It remains
to treat \(0.43N<T\le N/2\). Put \(L=m-r=2h+1\le T\),
\(F=(1+w)^m/(1-w)^{r+1}\), so \(K=[w^T]F\).
For \(T/50<p\le T\) the local formula in the lowering section
still holds without the restriction \(r<p\): only the step
connecting the local coefficient to K used this restriction.

Here is a replacement. Write \(m=pM+m_0,\ r=pR+r_0\) with
least nonnegative remainders. By Frobenius,
\[
 F\equiv (1+w)^{m_0}(1-w)^{p-1-r_0}
 \frac{(1+w^p)^M}{(1-w^p)^{R+1}}\pmod p .
\]
When \(p\nmid\binom TL\), we have \(L\bmod p\le u=T\bmod p\).
Hence \(m_0-r_0\le u\), so the initial polynomial has degree
strictly below \(p+u\). Only its coefficient at u can contribute
to K. Thus \(p\nmid K\binom TL\) implies
\([w^u]F\ne0\bmod p\), and the local pole has order \(a+1\)
provided \(u<p-a\).

For \(T<p\le2N\), the harmonic test applies because \(T>0.43N\).
Thus, counting just one power at each prime in the union, all
exceptions apart from the band endpoints divide the one integer
\((K/2^L)\binom TL\). Since \(2^{-L}\binom TL\le(3/2)^T\),
the prime number theorem and the same evaluation at 1/10 give
\[
 \log q\ge 2N-T/50-T\log15-2N\log(11/9)-o(N).
\]
Adding the central integral lower bound gives
\[
 \frac{\log(qD(j))}{N}\ge
 2-2\log(11/9)-\tfrac12(1/50+\log15+\tfrac12\log2)-o(1)
 >0.06
\]
eventually throughout this interval.

## Separation at arbitrary balanced orders

Let \(L=2h+1,\ T=L+2j\). At a fixed N and h consider starts with
\(T\ge N/2,\ 1/5\le L/T\le4/5\).
For sufficiently large N, distinct starts with \(q_jD(j)\le1\)
in this range are separated by at least \(\epsilon N\) for some
absolute positive epsilon. In particular there are only boundedly
many per order since \(T\le5L<20N\).

Suppose instead that along a sequence there are two such starts
j and \(j+g/2\) with \(0<g=o(N)\). Use primes \(p>T/50\)
dividing \(\binom TL\), so \(u=T\bmod p<L\bmod p\). By
Stirling's formula the binomial has log at least
\((\log5-(4/5)\log4)T-o(T)\). Prime powers below the cutoff
cost at most \(T/50+o(T)\) in log by the prime number theorem
and the carry bound on each valuation. Thus these primes have
log weight \(>0.48T\) eventually.

Discard those for which \(u+g\ge p-50\), of weight \(o(T)\)
by the prime number theorem on the finitely many intervals
near \(T/i\), \(2\le i\le50\). Both local tests now apply
with the same block index. Each prime where either coefficient
\(f_u,f_{u+g}\) of F is nonzero modulo p supplies at least two
powers to one denominator. The two log denominators together
are at most \(T\log2+o(T)\) by the central integral bound.
Thus simultaneous zeros have log weight \(>0.13T\) eventually.

The recurrence
\[
 (i+1)f_{i+1}=4N f_i+(i-L)f_{i-1}
\]
follows by differentiating F. At a simultaneous zero \(f_{u+1}\)
cannot vanish, since \(u<L\bmod p\) allows descent to \(f_0=1\).
Run the same recurrence over the rationals starting at
\(y_T=0,\ y_{T+1}=1\). Since \(T\equiv u\bmod p\) and the
intervening denominators are units, \(y_{T+g}=0\bmod p\).

Writing \(Y=\sum_{i>T}y_iw^i\), the recurrence gives
\[
 Y=(T+1)F(w)\int_0^w\frac{x^T}{(1-x^2)F(x)}\,dx.
\]
Both series outside the integration of monomials have integer
coefficients since F has constant term one and is integral.
Hence \(B=\operatorname{lcm}(T+1,\ldots,T+g)\) clears
\(y_{T+g}\). Indeed for any prime power
dividing a member of the interval and exceeding g, the interval
contains one multiple of that power whereas \(1,\ldots,g\)
contains none. Counting these levels in the factorial ratio gives
\(B\mid\binom{T+g}g\operatorname{lcm}(1,\ldots,g)\).
Thus \(\log B\le g\log(e(T+g)/g)+O(g)=o(T)\).
The recurrence has positive forward values and grows by at most
a factor 9 per step in the maximum of two consecutive values
since \(T\ge L,\ T\ge N/2\). Therefore \(By_{T+g}\) is a
positive integer of log size \(o(T)\), contradicting the
simultaneous prime weight. This proves separation.

More generally take any fixed \(0<\delta<1/2\) and
\(\delta\le x=L/T\le1-\delta\). Write
\(H(x)=-x\log x-(1-x)\log(1-x)\). Integrate over the interval
of radius \(1/T\) about \(1-x\), where the rescaled density is
bounded below uniformly in terms of delta. Since \(j=T(1-x)/2\)
and \(h=(Tx-1)/2\), this gives
\(\log D(j)\ge-TH(x)/2-O_\delta(\log T)\).
Use \(p>\eta T\) for a fixed \(0<\eta<H(\delta)/4\) in place
of \(p>T/50\), enlarging the endpoint margin to
\(\lceil1/\eta\rceil\); the block proof holds for any fixed
number of bands once p is large. The carry primes now have
weight at least \(T(H(x)-\eta-o(1))\) by Stirling. For the
second start the entropy changes by \(o(1)\), so jointly
exceptional primes have weight at least
\(T(H(x)/2-\eta-o(1))\), still a positive proportion.
The same contradiction proves separation with a constant
depending only on delta.

## Changing the order: odd gaps

In the same balanced region, two successful pairs \((j,h)\)
and \((j+A,h+B)\) with B odd must satisfy
\(|A|+|B|\ge\epsilon_\delta N\) for all sufficiently large N.
Order the pairs so \(B>0\), and suppose the distance is \(o(N)\).
Use the carry primes for the first pair as above. Discard also
those with u within \(2|A|+2B+O_\delta(1)\) of 0 or p; this
costs \(o(T)\) by the same finite-interval argument. The second
local test now uses the coefficient at \(u+2A+2B\) of
\((1-w^2)^B F(w)\). The entropy estimates still give joint
zeros of log weight \(\gg_\delta T\).

Use the two-sided recurrence with \(y_T=0,\ y_{T+1}=1\).
For each joint zero, \(f_{u+1}\ne0\), and comparison modulo p
forces
\[
 Z=\sum_{i=0}^B(-1)^i\binom Bi y_{T+2A+2B-2i}=0\bmod p.
\]
Indeed backward steps divide by \(u-s-L\), nonzero modulo p
for \(0\le s\le u\) by the carry condition; forward steps
divide by indices below p.

Put \(g=2|A|+2B\). The forward lcm bound still applies. For
backward steps put \(v_n=y_{L-1-n}\). Then
\((n+1)v_{n+1}=4Nv_n+(n-L)v_{n-1}\), starting at
\(n_0=L-1-T=-2j-1,\ v_{n_0}=0,\ v_{n_0+1}=(T+1)/(T-L)\).
The same integral formula with T replaced by \(n_0\) and prefactor
\((n_0+1)v_{n_0+1}=-(T+1)\) works formally through g steps:
integrate Laurent monomials term by term, stopping before exponent
-1 since \(g=o(j)\). Thus the lcm of \(2j-g+1,\ldots,2j\)
clears the backward values. Both directions have bounded step
growth depending only on delta since denominators are comparable
to T. The product of the two lcms clears Z and has log \(o(T)\);
the cleared integer also has log \(o(T)\) if nonzero.

To prove nonvanishing take a second solution, for \(i>L\),
\[
 b_i=(-1)^i\int_0^1 x^{i-L}(1-x^2)^h
             ((1-x)/(1+x))^{2N}\,dx .
\]
Writing W for the integrand without \(x^i\), including \(x^{-L}\)
but not the sign, differentiation of \(x^i(x^2-1)W\) gives
\(x^{i-1}W((i+1)x^2+4Nx-i+L)\); the boundary terms vanish.
This gives the same recurrence. The positive solution f and the
alternating solution b are independent. Hence y is a nonzero
multiple of \(f_i/f_T-b_i/b_T\).
The combination defining Z applied to \(f_i/f_T\) gives the
strictly positive coefficient ratio for \((j+A,h+B)\) versus
\((j,h)\), since the new generating function still has positive
coefficients. Applied to \(b_i/b_T\) it gives the weighted average
of \(x^{2A}(x^2-1)^B\) against \(x^TW(x)\,dx\), strictly negative
for odd B. Hence Z cannot vanish, contradicting the joint prime
weight. For even B this sign argument no longer works.

## Exact resonance at order gap two

For \(A=0,\ B=2\), four steps of the recurrence give
\[
 Z=y_{T+4}-2y_{T+2}
 =\frac{4N((4N)^2-1-(2T+5)(L+2))}
 {(T+2)(T+3)(T+4)}.
\]
Thus the proof by a nonzero transfer cannot extend unchanged to
even gaps. When \(N=4^s,\ s\ge1\), take
\[
 j=(7N+2)/3,\qquad h=(2N-5)/3 .
\]
These are integers, \(T=6N-1,\ L=(4N-7)/3\), so
\(2T+5=3(4N+1)\) and \(L+2=(4N-1)/3\).
Both orders are admissible and \(L/T\to2/9\), yet Z vanishes.
This is a counterexample to transfer nonvanishing, not to
separation of successful pairs.

Conversely in the balanced region the preceding joint-prime
argument forces this factorization for any two successful pairs
at the same start and orders h and h+2 once N is large.
Indeed if Z is nonzero its numerator has size polynomial in N.
There are at most as many resonant pairs at a fixed N as divisors
of \(16N^2-1\), since the factor \(L+2\) determines h and then
the complementary factor determines j.

## No triple resonance at a fixed start

Fix N and j and put
\[
 K_h=[x^{2N-1-h}](1+x)^{2j}(2+x)^{2N+h},\qquad
 I_h=\int_0^1 x^{2j}(1-x^2)^h
 \left(\frac{1-x}{1+x}\right)^{2N}dx .
\]
The ratio \(K_h/I_h\) is strictly log-concave on
\(0\le h\le2N-1\). Indeed \(I_h\) is strictly log-convex by
Cauchy-Schwarz, since \(1-x^2\) is not constant on the support.
For K let \(a_i=[x^i](1+x)^{2j}(2+x)^{2N+h}\), zero outside
its support, and \(r=2N-1-h\ge2\). The sequence a is log-concave:
each multiplication by \(c+x\) with c positive preserves this,
since the new adjacent minor is
\[
 c^2(a_i^2-a_{i-1}a_{i+1})+
 c(a_i a_{i-1}-a_{i-2}a_{i+1})+
 (a_{i-1}^2-a_{i-2}a_i),
\]
nonnegative by the ordered consecutive ratios and interval support.

Now \(K_h=a_r,\ K_{h+1}=2a_{r-1}+a_{r-2}\) and
\(K_{h+2}=4a_{r-2}+4a_{r-3}+a_{r-4}\). Termwise comparison
gives \(K_{h+1}^2\ge K_hK_{h+2}\) by log-concavity of a.
Division by the strictly log-convex I proves the assertion.

For a fixed positive j the transfer Z from h to \(h+B\)
vanishes precisely when
\[
 K_{h+B}/K_h=(-1)^B I_{h+B}/I_h
\]
by the two-solution formula. Hence both orders must have the
same ratio \(K/I\). Three distinct orders cannot share a value:
the logarithm at the intermediate order would strictly exceed
the common endpoint value. In particular the gap-two examples
cannot be extended to a third resonant order at that start.

Consequently, in the balanced region above there exists
\(\epsilon_\delta>0\) such that any three successful orders at
one start span at least \(\epsilon_\delta N\) for large N.
Otherwise along a sequence of triples with span \(o(N)\), the
joint-prime argument forces Z to vanish from the first order to
each of the other two, a contradiction. Partitioning the order
range into intervals of length \(\epsilon_\delta N/2\) gives
\(O_\delta(1)\) successful orders per start. This is not a
uniform bound on the total number as j varies.

## A two-dimensional bound in the balanced region

For fixed \(0<\delta<1/2\) there are \(O_\delta(N^{2/3})\)
successful pairs in the entire balanced region at each N.
By the small-degree and lowered-order exclusions we may restrict
\((s,t)=(j/N,h/N)\) to a compact rectangle inside
\(s>0,\ 0<t<2\): indeed \(N/2<T\le L/\delta\),
\(L/T,2j/T\ge\delta\), and \(2N-1-h>T/100\).
Enlarge this rectangle slightly within the open domain.

Write \(R=K_h/I_h\), with j now variable. All sufficiently close
successful pairs in scaled coordinates have exactly equal R.
Otherwise there would be a sequence with distance tending to zero
and unequal R. Equal orders are excluded by start separation;
for differing orders the mixed transfer must vanish by the
joint-prime and height argument, which precedes the parity step.
The two-solution identity then gives \(K'/K=(-1)^B I'/I\),
forcing B even and R equal. Hence a fixed finite partition into
small boxes suffices, with one R value per occupied box.

Define the two phases
\[
 A(v)=2s\log(1+e^v)+(2+t)\log(2+e^v)-(2-t)v,
\quad
 B(x)=2s\log x+t\log(1-x^2)+2\log((1-x)/(1+x)).
\]
Let v minimize A on the real line and x maximize B on (0,1).
They are unique, smooth and uniformly interior by strict curvature
and the endpoint derivatives. Set \(\Phi=A(v)-B(x)\).

Uniformly on this rectangle at lattice points,
\[
 \log R=N\Phi+\Psi+O_\delta(1/N),\quad
 \Psi=v+\tfrac12\log\frac{-B''(x)}{A''(v)}-\log(2\pi).
\]
Indeed Cauchy extraction on the circle of radius \(e^v\)
has integrand \(\exp(NA(v+i\theta))e^{v+i\theta}/(2\pi)\)
near zero, the extra factor coming from the -1 in the index.
Away from zero the relative modulus is at most
\(\exp(-cN\theta^2)\) on \([-\pi,\pi]\) by taking absolute
values of the two binomials. The real integral for I has the
same bound in \(x'-x\) by strict concavity with curvature bounded
away from zero. In both cases scale the displacement by
\(1/\sqrt N\), retaining scaled arguments \(|u|\le N^{1/12}\).
Taylor expansion after removing the Gaussian gives the constant
amplitude plus an odd polynomial times \(N^{-1/2}\) and a remainder
\(O((1+|u|^6)/N)\), uniformly by compactness. The odd term
integrates to zero, the tails are exponentially small in
\(N^{1/6}\), and the two leading factors are
\(e^v/\sqrt{2\pi N A''(v)}\) and \(\sqrt{2\pi/(-NB''(x))}\).

By implicit differentiation the Hessian of \(\Phi\) is
\(-aa^t/A''+bb^t/B''\), where a and b are the parameter
gradients of \(A'\) and \(B'\), respectively. The signs of a
are (+,+), those of b are (+,-); hence the Hessian is uniformly
negative definite by compactness. Also
\(\Phi_s=2\log((1+e^v)/x)>0\). These bounds persist for
\(P=\Phi+\Psi/N\) since \(\Psi\) is smooth on the rectangle.

In each occupied box use the curve \(P(s,t)=\log(R)/N\).
It is a graph \(s=f(t)\) with bounded slope and
\(0<c\le f''\le C\) by twice differentiating the equation.
The graph extends across the box within the enlarged rectangle:
at an occupied point the level error is \(O(N^{-2})\), and
we can take boxes smaller than the enlargement margin divided
by twice one plus twice the uniform slope bound. Consequently
all candidate points satisfy \(|j-Nf(h/N)|\le C_1/N\).

Split the h-axis in each box into intervals of length
\(H=\epsilon N^{1/3}\). Subtracting a tangent line leaves
vertical deviations \(O(H^2/N+1/N)\), so the doubled area of
any candidate triangle in an interval is \(O(H^3/N+H/N)<1\)
for small fixed epsilon and large N. Integrality forces
collinearity. At each h there is at most one point. For three
collinear points at \(h_1<h_2<h_3\), the chord gap of the
curve at the middle point is at least
\(c(h_2-h_1)(h_3-h_2)/(2N)\) by convexity after subtracting
the quadratic of second derivative c/N. It is at most
\(2C_1/N\) by collinearity. Thus taking the first and last
points as endpoints bounds their separation by a constant
whenever a third point exists. Each interval contains boundedly
many candidates, proving the claimed count.

## Subpower bound in the balanced region

In fact the count is \(O_{\delta,\epsilon}(N^\epsilon)\) for
every fixed positive epsilon. Retain the compact rectangles and
the finite boxes with exact common R from the preceding proof.

First no limiting level graph \(s=f(t)\) of \(\Phi\) has an
algebraic arc. Otherwise restrict to an interval on which f is
algebraic and analytic. The saddle equations are rational after
writing \(y=e^v\), so y and x are algebraic functions of t there.
The gradient components are
\[
 \Phi_s=\log U,\quad \Phi_t=\log V,\qquad
 U=((1+y)/x)^2,\qquad V=y(2+y)/(1-x^2).
\]
Thus \(f'\log U+\log V=0\). Differentiating gives
\(\log U=-(f'U'/U+V'/V)/f''\), algebraic since \(f''>0\)
and derivatives of algebraic functions are algebraic. If U is
nonconstant, t is algebraic over the rational function field in U
by the polynomial relation between them. Hence \(\log U\) is
algebraic over that field. On an interval of values \(z=\log U\)
this gives a nontrivial relation \(\sum_i P_i(z)e^{iz}=0\)
with polynomial coefficients and nonnegative integer indices i
(here i is an index, not the imaginary unit). By analyticity
this holds on the whole real line, impossible by the largest
exponent as z tends to positive infinity. Hence U is constant,
and the identical argument for \(\log V=-f'\log U\) forces V
constant. A constant gradient along the arc contradicts the
nonsingular Hessian.

For any fixed integer M we can interpolate the exact lattice
values of \((\log R)/N\) by smooth functions \(P_N\) converging
to \(\Phi\) in \(C^M\) on the enlarged rectangle. Indeed the
two saddle expansions above extend to arbitrary fixed order.
More explicitly, after Gaussian extraction use \(\lambda=N^{-1/2}\).
The phase remainder in the exponential begins at
\(\lambda u^3\); on the truncated range its absolute value is
bounded by \(C\lambda |u|^3\). Its first k derivatives in
lambda are bounded by polynomials in \(|u|\) for each fixed k,
by the analytic Taylor series at the saddle, uniformly for
\(0\le\lambda'\le\lambda\). The same holds for the amplitude.
Thus Taylor remainders after integration are bounded by a constant
times the first omitted power of lambda, using the Gaussian
majorant times a polynomial. Odd powers integrate to zero by
parity. All coefficients are smooth in the parameters. Taking
logs gives a smooth finite expansion with uniform value error
\(O(N^{-M-2})\) on lattice points. Add each residual times
a fixed smooth bump equal to one at its center and supported
in a disk of radius \(1/(3N)\) around that lattice point.
The supports are disjoint, so derivatives through order M cost
at most \(O(N^{-2})\). One may work on a slightly larger compact
rectangle throughout to avoid boundary issues.

Fix degree d and normalize real polynomials Q of degree at most d
to coefficient norm one. There is a finite integer k such that
at every point of every limiting level graph, at least one of
the derivatives of \(Q(f(t),t)\) of orders 0 through k is
bounded away from zero uniformly. Otherwise compactness of the
rectangle and coefficient sphere gives a limiting point and Q
where all derivatives vanish (implicit derivatives are continuous
functions of the point since \(\Phi_s>0\)). Analyticity then
gives a forbidden algebraic arc. Take M at least k+1. The same
lower bound, halved, holds for the corresponding level graphs
of \(P_N\) for large N by convergence in \(C^M\). All derivatives
through k+1 are uniformly bounded, so on any sufficiently short
interval some derivative through order k stays nonzero throughout.
By Rolle's theorem Q has at most k zeros along that graph there.

Use all \(D=(d+1)(d+2)/2\) monomials of total degree at most d
and also require \(M\ge D\). In a box all candidate points lie
exactly on one level graph of \(P_N\), with the same uniform
implicit graph bounds as before. On any t-interval of length
\(\ell\), the evaluation determinant at D such points has
absolute value \(O_d(\ell^{D(D-1)/2})\), by Newton divided
differences along the graph: factoring the Vandermonde leaves
entries bounded by the respective derivative bounds divided by
factorials. But multiplying each column of degree i by \(N^i\)
makes it integral, with total exponent \(E=d(d+1)(d+2)/3\).
Thus for \(\ell=c_d N^{-2E/(D(D-1))}\) with small enough
constant all these determinants vanish. The evaluation matrix
on the entire interval has rank below D, even if there are fewer
than D points. A normalized Q therefore vanishes at all of them,
so there are at most k candidates there for large N. Constants
may depend on the fixed rectangle. Covering all boxes gives
\(O_{\delta,d}(N^{8/(3(d+3))})\), since
\(2E/(D(D-1))=8/(3(d+3))\). Taking d large proves the claim.

## Excluding sublinear starting indices

For \(N\to\infty,\ j=o(N)\) and any admissible h, the product
\(qD(j)\) tends to infinity. Suppose otherwise and pass to a
subsequence of bounded products. By the small-degree and reduced
order estimates, \(T>N/2,\ r>T/100\) eventually. Recall
\(L=2h+1,\ m=L+r=2N+h,\ T=L+2j\). After further extraction
\(L/m\to\alpha\in(0,1)\), bounded away from both endpoints.

Put \(b=\lfloor1/\alpha\rfloor+1\), so \(1<b\alpha<2\).
Choose a small fixed \(\epsilon>0\) and take
\(b-2\epsilon<m/p<b-\epsilon\). Since \(b(1-\alpha)\)
lies strictly between b-2 and b-1, for sufficiently small
epsilon and large N we have
\[
 \lfloor m/p\rfloor=b-1,\quad \lfloor r/p\rfloor=b-2,\quad
 \lfloor L/p\rfloor=\lfloor T/p\rfloor=1 .
\]
In particular \(p>T/2\) with a linear margin. Such primes have
total log weight \(\gg_\alpha N\) by the prime number theorem.
They divide neither \(\binom mL\) nor \(\binom TL\), since
\(p^2>m,T\) and \(2j<p\).

Expanding K in the first factor gives the exact identity
\[
 K=2^L\frac{\binom mL}{\binom T{2j}}\,J,\qquad
 J=\sum_{i=0}^{2j}2^i\binom ri\binom T{2j-i}.
\]
Indeed the coefficient with i powers from \((1+x)^{2j}\)
contains \(\binom{2j}i\binom m{r-i}\), which transforms by
cancelling factorials. By Vandermonde,
\(1\le J\le 2^{2j}\binom{r+T}{2j}=\exp(o(N))\), including
the empty shift \(j=0\). Thus only log weight \(o(N)\) can
be lost to primes dividing K in this interval. All remaining
primes give double poles by joint accounting, since \(a=1\)
and \(u=T-p<p-1\). Hence \(\log q\gg_\alpha N\).

For fixed \(0<\rho<1/4\) the central integral formula restricted
to \([\rho,2\rho]\) gives
\(D(j)\gg_\rho N^{-2}\rho^j(1-2\rho)^h\). Thus
\(\liminf N^{-1}\log D(j)\ge2\log(1-2\rho)\) for every such
rho, contradicting bounded products on letting rho decrease
to zero. This also proves by a diagonal argument that every
successful pair has \(j\ge cN\) eventually for some absolute
\(c>0\).

## Including the small-order boundary

For every fixed positive \(\epsilon\), the total number of
successful pairs at scale N is \(O_\epsilon(N^\epsilon)\),
without a balance restriction. Indeed the preceding exclusions
give \(j\ge cN,\ T>N/2,\ r>T/100\) for large N. Hence
\(T<200N\) and \(h/N\le2-1/200\). The scaled parameters
lie in a compact rectangle with s bounded away from zero but
now allowing t=0.

To recover the common-R property consider two distinct successful
pairs at distance \(o(N)\), passing to a subsequence where both
scaled pairs have the same limit. A positive limiting t was
already handled. Suppose \(h=o(N)\) for both. Then
\(\log q_j=o(N)\): in the integral for D restrict x to
\([1-2\rho,1-\rho]\) for fixed \(0<\rho<1/4\). This gives
\(D(j)\gg_\rho N^{-2}(1-2\rho)^j\rho^h\), and one lets
rho decrease to zero, using \(j=O(N)\).

Order the pairs by nondecreasing h. Take
\(0.55T<p<0.75T\) with T for the first pair. Both tests
are in block one, with remainders linearly far from 0 and p.
The total log weight is \(0.20T+o(T)\); all but weight
\(o(N)\) must be joint zeros since both denominators have
sublinear logs. Discard primes dividing
\[
 f_L=[w^L]F=2^L\binom mL .
\]
This identity is the K expansion at start zero. Its log is
\(o(N)\) because \(L=2h+1=o(N)\) and \(m=O(N)\).

For each remaining joint zero we have \(L<u=T-p<p-1\).
If \(f_{u+1}=0\bmod p\), recurrence descent from u to L gives
\(f_L=0\bmod p\), impossible. Only steps with index strictly
above L are needed. The mixed transfer, including its backward
steps, stays linearly far from both L and p since its length
is \(o(N)\). Its denominator and size estimates are unchanged
as \(j\gg N\) in the sense of a constant lower bound times N.
Thus Z vanishes, and the two-solution identity forces equality
of R. For equal orders use the increasing start direction,
where the transfer is strictly positive, ruling out that case.

Finally the compact-rectangle argument for R extends through
\(t=0\). On a slightly enlarged rectangle choose \(t>-1\)
and \(s+t>0\). The limiting slopes of A at the two ends are
\(-(2-t)\) and \(2(s+t)\), of opposite signs. In B the two
logarithms at \(1-x\) and \(1+x\) have coefficients \(t+2\)
and \(t-2\); the negative second derivative contribution from
the former dominates the positive contribution from the latter
at \(t=0\). For slightly negative t this remains true for the
full B since \(-2s/x^2\) is bounded away from zero in magnitude
and the other two terms together are at most \(-2t\).
All critical points remain uniformly interior. The expansions
are only needed at lattice points with nonnegative h, and the
smooth leading functions extend across the boundary. Set the
interpolation residuals to zero outside the admissible lattice.
The curvature, nonalgebraicity and determinant arguments therefore
give the claimed count on the full rectangle.

## Finite rectangular certificates

For \(1/3\le x\le2/3\), \(t(x)=4\operatorname{artanh}\sqrt{x}<5\).
In the convolution term of the rescaled density retain kernel
arguments in [-1,1], of mass \(1-e^{-N}>1/2\). The other factor
is at least \(1/(4\pi^2+36)>1/80\). Thus \(b_N(t(x))>1/160\),
and the integral formula gives
\[
 D(j)>\frac{3^{-(j+h)}}{960N^2}.
\]
The script gamma_fourier_sieve.py tests \(0\le j\le8N\) and
\(0\le h<2N\). It uses odd primes with \(p^2>\max(20N-1,2N)\).
Below or at T it counts \(a+1\) powers if \(u<p-a\) and
\(p\nmid f_u\); above T through 2N it counts one power if both
the harmonic residue and \(f_T\) are units. These tests use only
the local identities, with \(a<p\), not asymptotic estimates.
When the resulting divisor does not exceed \(960N^2 3^{j+h}\)
the script computes the exact rational denominator instead.

For N=16,32,64,128 respectively the exact fallback was needed
for 223,211,4,0 pairs. All 348640 pairs satisfy \(qD(j)>1\).
No conclusion for other scales or larger j follows from this scan.

## Three adjacent forms and a rational correction

Fix j at least one and order h. Write \(P_j\) for the difference
polynomial and \(D_j=\int P_j(v)/(N^2+v)\,d\lambda(v)\).
With \(T=2(j+h)+1,\ L=2h+1\), put
\[
 A=(T+1)(T+2),\quad B=(T+1)(T+1-L)+T(T-L),\quad
 C=(T-L)(T-1-L).
\]
Eliminating the intervening coefficients in
\((i+1)f_{i+1}=4X f_i+(i-L)f_{i-1}\) gives
\(Af_{T+2}=(16X^2+B)f_T-Cf_{T-2}\).
Since \(P_j(-X^2)=(-1)^h f_T(X)/(4X)\), this is a polynomial
identity. Consequently
\[
 A D_{j+1}-(16N^2+B)D_j+C D_{j-1}=-16 M_j,\qquad
 M_j=\int P_j(v)\,d\lambda(v).
\]
The right side is rational by the moments; the gamma coefficient
cancels exactly. In fact it is independent of N and k: the
comparison measure integrates every positive-degree comparison
polynomial to zero, leaving only the original Binet measure.

Moreover \(M_j>0\): the constant half of the original density
relative to the comparison measure integrates to zero as well.
The remaining half has Fourier density \(g(t)=1/(4\pi^2+t^2)\)
as above. Therefore
\[
 M_j=\tfrac18\int_{\mathbb R} X^j(1-X)^{h+1}g(t)\,dt .
\]
For any positive integer w the modified combination
\[
 (16N^2+B+w)D_j-A D_{j+1}-C D_{j-1}=wD_j+16M_j
\]
retains a nonzero gamma coefficient at admissible h.

Suppose p is a prime passing the local block test for \(D_j\)
with \(v_p(b_j)=-a-1\). Require also \(u+a<p-2\).
Then \(p^a M_j\) is p-integral. Indeed the reduction of
\(p^aP_j\) is a multiple of \((1-st^d)^a S(t)\), where
\(\deg S\le(u+a-1)/2<d-1\). Hence all coefficients at
moment poles (indices ld-1) vanish modulo p. Every moment
used here has at most a simple pole since the largest Bernoulli
index is \(T+1<(a+1)(p-1)\) and \(a<p\).

At the endpoint order, let \(\mathcal P\) be the primes used in
the nine-band proof, with the stricter margin above (only boundedly
many additional exclusions). Write \(W=\sum_{p\in\mathcal P}\log p\),
so \(W\ge(0.9-\log2-o(1))T\). Each such prime not dividing w
still contributes at least two powers to the modified denominator
\(q'\). Since \(M_j>0\),
\[
 \log(q'(wD_j+16M_j))\ge
 2W-\log w+\log D_j .
\]
Consequently the modified form still diverges after clearing
denominators whenever \(\limsup(\log w)/T<1.8-2.5\log2\).
This includes every positive polynomial-size weight. It does
not cover arbitrary signed combinations of the three forms.

## Short signed filters at the endpoint

Fix \(h=2N-1\), \(T=2(j+h)+1\), and let \(d=o(T)\).
For integer weights define \(P(x)=\sum_{i=0}^d w_i x^i\),
\(W=P(1)\), and \(E=\sum_i w_iD_{j+i}\). Let q be the
denominator of the rational part of E. If W is zero then E
is rational, since the gamma coefficient is independent of j.
For \(W\ne0\),
\[
 \log q\ge 2(1-\log2-o(1))T-2\log|W|.
\]

Indeed fix any integer \(B>2\) and use the endpoint proof
with \(T/B<p\le T\), \(a=\lfloor T/p\rfloor,\ u=T-ap\).
As before discard primes dividing \(\binom T{2h+1}\) and also
require \(u+2d<p-a\). The extra endpoint loss is \(o_B(T)\)
by the prime number theorem on finitely many intervals of
length \(O_B(d+1)\). All shifts have the same block a, with
remainder \(u+2i\ge (2h+1)\bmod p\). Thus
\[
 p^{a+1}b_{j+i}\equiv
 \frac{(4N)^{a-1}}{a!\,a}\,2^{(2h+1)\bmod p}\pmod p
\]
independently of i. Every surviving prime not dividing W
contributes at least two powers. This gives the bound with
\(1-1/B\) in place of 1, and then B can be taken arbitrarily
large after taking the lower limit.

If P does not change sign on [0,1], then
\[
 \log(q|E|)\ge (2-\tfrac52\log2-o(1))T-\log|W|.
\]
To see this, fix \(0<\eta<1/4\) and partition
\(I=[1/2-\eta,1/2+\eta]\) into \(d+1\) equal subintervals.
In the middle half of each choose a point where \(|P|\) is at
most \((d+1)\int_I |P|/\eta\). Two such points with index
gap k are separated by at least \(k\eta/(d+1)\).
Lagrange interpolation at 1 therefore gives
\[
 |W|\le \frac{d+1}{\eta}
 \left(\frac{d+1}{\eta}\right)^d\frac{2^d}{d!}\int_I |P|.
\]
The prefactor has log \(o_\eta(T)\). By constant sign and the
uniform density lower bound on I,
\(|E|\gg_\eta N^{-2}(1/2-\eta)^{j+h}\int_I |P|\).
First take the lower limit in T and then let eta decrease to zero.
Combining with the denominator bound proves the assertion.
In particular no such filter with \(\log|W|=o(T)\) can work,
even for arbitrarily large individual coefficients. This includes
squares of integer polynomials with value one at 1, but not
filters whose polynomial changes sign in the integration interval.

## Antisymmetric filters at the central start

Let \(j=h=2N-1,\ T=4h+1\) with the same notation as above.
Suppose \(P(1-x)=-P(x)\) and P is of constant sign on
\([0,1/2]\), with \(W\ne0\). This includes
\((1-2x)^{2l+1}Q(x(1-x))^2\) for \(Q(0)\ne0\).
Even though P changes sign, the same exponential lower bound
holds for \(d=o(T)\).

Indeed write \(a_N(x)=x^{-1/2}b_N(t(x))\) with the density
and inverse transformation of the sharp endpoint estimate.
The convolution \(K_N*g\) is decreasing on the positive half-line:
by layer cake for g it suffices to convolve \(K_N\) with the
indicator of \([-r,r]\), whose convolution has derivative
\(K_N(t+r)-K_N(t-r)\le0\) there. Hence \(b_N\) is decreasing.
Folding the integral gives
\[
 2N^2 E=\int_0^{1/2}[x(1-x)]^h P(x)
             (a_N(x)-a_N(1-x))\,dx .
\]
The last factor is positive and on
\(I=[1/2-\eta,1/2-\eta/2]\), \(0<\eta<1/4\), is bounded
below uniformly in N by a positive constant depending on eta:
use \(b_N(t(1-x))(x^{-1/2}-(1-x)^{-1/2})\) as a lower bound.
Thus interpolation on I as before yields
\[
 \log|E|\ge \log|W|+h\log(1/4-\eta^2)-o_\eta(T).
\]
Taking the lower limit and then letting eta tend to zero gives
\(\log(q|E|)\ge(2-\tfrac52\log2-o(1))T-\log|W|\).
In particular subexponential nonzero W again precludes success.

For \(P=1-2x\) one can quantify the loss directly. On the interval
\(1/(8\sqrt h)\le1/2-x\le1/(4\sqrt h)\) the difference of
densities is at least a constant times \(h^{-1/2}\), by the same
lower bound and the mean value theorem. P is at least
\(1/(4\sqrt h)\), and \([x(1-x)]^h\ge4^{-h}(1-1/(4h))^h\).
Hence \(D_h-2D_{h+1}\gg4^{-h}/(N^2 h^{3/2})\) at fixed
order h. The sign change at the peak cannot yield an additional
exponential saving.

## Every fixed signed filter at the central start

At \(j=h=2N-1\), let P be any fixed integer polynomial with
\(P(1)\ne0\). No sign restriction is necessary. Write
\(y=x-1/2,\ P(x)=y^l Q(y)\) with \(Q(0)\ne0\).
The limiting amplitude after removing \(y^l\) is
\[
 A(y)=\frac{Q(y)(1/2+y)^{-1/2}}{4\pi^2+t(1/2+y)^2}.
\]
If l is even its constant term suffices. For odd l the linear
and cubic coefficients of A cannot both vanish.

Indeed set \(\tau=4\log(1+\sqrt2)\), \(v=t'(1/2)=4\sqrt2\).
Then \(t''(1/2)=v\), and
\(\Delta=t(1/2+y)-\tau=vy+vy^2/2+cy^3+O(y^4)\)
has algebraic coefficients through degree three. Normalize
\[
 A(y)/A(0)=
 \frac{1+a_1y+a_2y^2+a_3y^3+O(y^4)}
 {1+\alpha\Delta+\beta\Delta^2},\qquad
 \beta=(4\pi^2+\tau^2)^{-1},\quad\alpha=2\tau\beta ,
\]
where the numerator coefficients are algebraic. Vanishing of
the linear term forces \(a_1=\alpha v\), so alpha is algebraic.
Moreover \(0<a_1\le v/(2\pi)<1\) by AM-GM.
Under this condition the cubic coefficient of the normalized
quotient is
\[
 a_3-\alpha c-a_1(a_2-\alpha v/2)+\beta v^2(a_1-1).
\]
If it too vanished, beta and then \(\tau=\alpha/(2\beta)\)
would be algebraic. This contradicts Hermite-Lindemann since
\(\exp(\tau/4)=1+\sqrt2\) and \(\tau\ne0\).

Let n be the first nonzero even degree of \(y^lA(y)\), with
coefficient C. Thus n=l for even l, and n is l+1 or l+3 for
odd l. On a fixed neighborhood of zero, replacing g by the
actual density \(b_N\) in A costs \(O(N^{-2})\) uniformly:
the kernel \(K_N\) has zero first moment and second moment
\(2/N^2\), g has bounded second derivative, and the remaining
Laplace term is exponentially small there. The tails outside
this neighborhood are exponentially negligible by the global
density bound. Therefore
\[
 2N^2 E\sim C\,4^{-h}h^{-(n+1)/2}
 \int_{\mathbb R}u^n e^{-4u^2}\,du .
\]
Indeed use symmetry and scale \(y=u/\sqrt h\); the density
error costs \(O(4^{-h}N^{-2}h^{-(l+1)/2})\), smaller even
when \(n=l+3\). The short-filter denominator estimate now
gives \(\log(q|E|)\ge(2-\tfrac52\log2-o(1))T\).
This is pointwise in P, not uniform over varying polynomials.

## Fixed affine starts and signed filters

Keep \(h=2N-1\), fix rational \(\lambda>0,b\), and take
\(j=\lambda h+b\) whenever integral. For any fixed integer P
with \(P(1)\ne0\), the same exponential exclusion holds.
Put \(s=\lambda/(1+\lambda)\) and
\(\phi(x)=\lambda\log x+\log(1-x)\). Around its maximum s
choose the analytic coordinate y with
\[
 x(0)=s,\quad x'(0)=1,\qquad
 \phi(x(y))=\phi(s)+\phi''(s)y^2/2 .
\]
This is obtained by inverting the signed square root of
\(2(\phi(x)-\phi(s))/\phi''(s)\). The Taylor coefficients are
algebraic and \(x''(0)=-\phi'''(s)/(3\phi''(s))\).
For \(l=\operatorname{ord}_s P\) the new numerator after removing
\(y^l\) is \(P(x(y))x(y)^{b-1/2}x'(y)/y^l\), analytic with
nonzero algebraic constant and algebraic Taylor coefficients.

Now put \(\tau=t(s),\ v=t'(s)=2/(\sqrt{s}(1-s))\) and
\[
 \kappa=\frac{t''(s)}{t'(s)}+x''(0)
 =\frac{3s-1}{2s(1-s)}+\frac{2(1-2s)}{3s(1-s)}
 =\frac{1+s}{6s(1-s)}.
\]
In the preceding quotient expansion the new increment is
\(vy+\kappa vy^2/2+cy^3+O(y^4)\). If the linear term vanishes,
\(a_1=\alpha v\le v/(2\pi)<\kappa\), since
\(6\sqrt{s}<\pi(1+s)\). The cubic coefficient becomes
\[
 a_3-\alpha c-a_1(a_2-\alpha\kappa v/2)
 +\beta v^2(a_1-\kappa).
\]
Its vanishing would again make \(\tau\) algebraic, impossible
since \(\exp(\tau/2)=(1+\sqrt{s})/(1-\sqrt{s})\).
Thus the first nonzero even term still has degree \(n\le l+3\).
The Gaussian argument gives
\(\log|E|=h\phi(s)+O(\log h)\); outside a fixed neighborhood
of s one may absorb a fixed number of powers of the phase
to make the endpoint factor \(x^{b-1/2}\) integrable.
Since \(\phi(s)/(1+\lambda)\ge-\log2\), the earlier exponential
bound follows.

### Arbitrary starts for filters with rational sign changes

For fixed P with \(P(1)\ne0\) and only rational odd-multiplicity
roots in (0,1), the bound holds for arbitrary nonnegative starts.
Pass to a subsequence where \(j/(j+h)\to s\in[0,1]\).
If P does not change sign at s, the phase
\(s\log x+(1-s)\log(1-x)\) has a strict maximum at s (with
the endpoint interpretation). A fixed subinterval arbitrarily
close to s where P is bounded away from zero gives a lower
exponential rate arbitrarily close to that maximum, whereas
the opposite sign outside a fixed neighborhood is exponentially
smaller. This uses the polynomial global density bound and the
compact interior density lower bound. The maximum is at least
\(-\log2\).

Otherwise set \(\lambda=s/(1-s)\), and take a small closed
neighborhood of s containing no other root. Reverse the overall
sign so that P is positive to the right. In this neighborhood
divide the integral by \(s^{j-\lambda h}\); it is increasing in
\(b=j-\lambda h\) because \((x/s)^b P(x)\) is pointwise
increasing. At fixed b the linear coefficient of the normalized
amplitude above is a constant plus \(b/s\). Hence for sufficiently
large fixed positive and negative integer offsets the two local
integrals have opposite signs, with the positive sign for the
positive offset, and log magnitude \(h\phi(s)+O(\log h)\).
These comparisons use real exponents in the integral only.
For b outside the two offsets, monotonicity gives the corresponding
lower bound in absolute value. The scaling factor \(s^b\) costs
only \(\exp(o(h))\) since \(b=o(h)\), and the tails are still
exponentially smaller by the strict phase maximum. Between the
offsets b takes only finitely many values since \(\lambda\) is
rational and j,h are integers. Apply the fixed affine result to
each. This proves the claimed lower bound along every converging
subsequence of peak locations and hence uniformly in the start
for the fixed P. An irrational sign-change location does not give
the finite-offset reduction.

## Irrational sign changes: separation across scales

Fix the integer filter P with nonzero W at the endpoint order.
For each irrational sign change s, put \(\lambda=s/(1-s)\),
an algebraic irrational. Along successful pairs \(q|E|\le1\)
with peak tending to s, the preceding comparison first forces
\(b=j-\lambda h\) to remain bounded. In fact
\[
 b=b_*+O(1/h)
\]
for a constant depending only on P and s. Indeed the local
Gaussian expansion for odd l, after removing the factor
\(s^b e^{h\phi(s)}h^{-(l+2)/2}/(2N^2)\), is a nonzero
constant times \(b/s+C\), plus \(O(1/h)\), uniformly on
bounded b. This follows by keeping the linear term and bounding
the cubic remainder after taking the even part; the density
replacement costs only \(O(h^{1/2}N^{-2})\) in these units.
The opposite tails are exponentially negligible. The denominator
lower bound makes the normalized expression exponentially small,
so \(b_*=-sC\). No algebraicity of this constant is assumed.

Write \(h=2^{k+1}-1\). For two such candidates at exponents
\(k<k'\), put \(X=2^{k'+1},Y=2^{k+1},Z=j'-j\).
Subtracting cancels the unknown offset and gives
\[
 |Z-\lambda(X-Y)|\ll 1/Y .
\]

Fix \(C>1\). There cannot be infinitely many such pairs with
\(k'\le Ck\) and \(k\to\infty\). Apply the p-adic Subspace
Theorem (Schlickewei; see [Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf))
with real forms \(X,Y,Z-\lambda(X-Y)\) and the coordinate forms
at 2. Both triples are linearly independent at their respective
places. The product is \(O(1/Y)\) since the two powers of two
cancel against their 2-adic norms. Dividing by the gcd, a power
of two, does not change the product. Since the primitive height
is \(O(X)\) and \(Y\ge X^{1/C}\), this is a negative power
bound in that height. Thus the points lie in finitely many
proper rational linear subspaces.

If \(k'-k\to\infty\) on a subsequence in one such subspace,
dividing a fixed rational relation by X and taking limits gives
\(a+c\lambda=0\), forcing \(a=c=0\), impossible since \(Y>0\).
If the gap is fixed at d, apply the two-dimensional version to
\((Y,Z)\) with real forms \(Y,Z-(2^d-1)\lambda Y\) and the
coordinate forms at 2. The product is again \(O(1/Y)\).
The resulting finitely many rational slopes cannot converge
to the irrational \((2^d-1)\lambda\).

Hence for one fixed irrational root the ratio of consecutive
successful exponents tends to infinity if there are infinitely
many. There is eventually at most one j per root per k by the
offset bound. Summing over the finitely many roots, the number
of successful pairs through exponent K is \(o(\log K)\), counting
only sufficiently large scales. This does not rule out an infinite
sequence at extremely separated scales.

## Slowly growing filters at the central start

Take \(j=h=2N-1\) and allow integer polynomials P depending on N,
with \(P(1)\ne0\), degree \(d=o(\log N)\) and maximum coefficient
\(H=N^{o(1)}\). Write \(y=x-1/2,\ P(x)=y^lQ(y)\) as before.
The coefficients of Q have common denominator dividing \(2^d\)
and absolute values at most \((d+1)2^d H\). Thus \(|Q(0)|\)
is between \(N^{-o(1)}\) and \(N^{o(1)}\). The normalized numerator
coefficients \(a_1,a_2,a_3\) of the central expansion are rational
of height \(N^{o(1)}\); derivatives through order five are bounded
by \(N^{o(1)}\) for the normalized amplitude on \(|y|\le1/4\).

Use \(J_i=\int_{-1/2}^{1/2}|y|^i(1/4-y^2)^h\,dy\).
Beta integration gives
\[
 J_{i+2}/J_i=(i+1)/(4(i+2h+3)).
\]
For \(0\le i\le d+6\) we have
\(\log J_i=-h\log4+o(h)\) by restricting to
\([1/(8\sqrt h),1/(4\sqrt h)]\). Hence if \(q|E|\le1\),
the normalized integral \(2N^2E/A(0)\) must be exponentially
small compared to every such \(J_i\), by the short-filter
denominator bound. The tails \(|y|>1/4\) are likewise negligible.

For even l the normalized integral is \(J_l(1+o(1))\), impossible.
For odd l set \(\theta=\alpha v\) and let \(C_3\) be the cubic
coefficient of \(A(y)/A(0)\). Taking the odd part through degree
three gives the necessary condition
\[
 a_1-\theta+C_3\frac{l+2}{4(l+2h+4)}
 =O(N^{-2+o(1)}).
\]
Indeed the fifth-order remainder costs \(N^{o(1)}J_{l+5}/J_{l+1}\)
after normalization. The density error and its first derivative
are both \(O(N^{-2})\) on the central interval by the symmetric
kernel estimate applied to g and its derivative, so its odd
part costs \(N^{-2+o(1)}J_{l+1}\) before division by \(J_{l+1}\).
In particular \(|a_1-\theta|\le N^{-1+o(1)}\).

Along successful scales \(|C_3|=N^{o(1)}\) in the two-sided
logarithmic sense. For the lower bound, suppose
\(|C_3|\le N^{-\epsilon}\) infinitely often for fixed
\(0<\epsilon<1\). In the cubic formula replace alpha by
\(a_1/v\), introducing error \(N^{-1+o(1)}\). The resulting
expression is
\[
 a_3-a_1c/v-a_1(a_2-a_1/2)+\beta v^2(a_1-1).
\]
Since \(a_1\to\theta<1\), setting this expression to zero
defines an algebraic approximation \(\beta_*\) to beta within
\(O(N^{-\epsilon})\). Both \(\beta_*\) and
\(\tau_*=a_1/(2v\beta_*)\) belong to the fixed field
\(\mathbb Q(\sqrt2)\) and have logarithmic height \(o(\log N)\).
Thus \(0<|\tau-\tau_*|\ll N^{-\epsilon}\), with nonvanishing
by Hermite-Lindemann. This contradicts the nonhomogeneous
linear forms estimate of [Waldschmidt, Acta Arith. 37 (1980),
pp. 257-258](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37125.pdf):
for one fixed logarithm of \(1+\sqrt2\), fixed degree and fixed
admissible V and E, take W at least both coefficient heights
and 1. The lower bound is \(\exp(-O(W))=N^{-o(1)}\).

The necessary condition therefore gives
\[
 0<|a_1-\theta|=N^{-1+o(1)},\qquad
 \theta=\frac{8\sqrt2\,\tau}{4\pi^2+\tau^2}.
\]
If there are infinitely many successes, theta must be a Liouville
number: the rational approximants have denominator \(N^{o(1)}\),
cannot equal theta, and their denominators must tend to infinity
by discreteness on bounded intervals. Thus every fixed power of
the reciprocal denominator eventually exceeds the approximation
error. This is a necessary condition only; no irrationality
measure for theta is assumed here.

Also, for two successful exponents \(k<k'\le Ck\) with C fixed,
the rational approximants must coincide eventually: distinct
ones differ by at least \(2^{-o(k)}\). Their common error then
forces \(k'/k=1+o(1)\). Thus no fixed interval of ratios
\([1+\epsilon,C]\) can recur infinitely often.

### Removing clusters of nearby exponents

In fact no fixed C allows infinitely many distinct successful
exponent pairs \(k<k'\le Ck\). Suppose otherwise along a sequence
with \(k\to\infty\). By the preceding paragraph the linear
coefficients coincide; write \(a=a_1=a'_1\), and \(k'/k\to1\).
Thus \(N'=DN\) with \(D=2^{k'-k}=N^{o(1)}\) even.

Set \(U=a_3-ac/v-a(a_2-a/2)\) and \(V=v^2(a-1)\).
The cubic expansion and \(a-\theta=O(N^{-1+o(1)})\) give
\(C_3=U+\beta V+O(N^{-1+o(1)})\); the second filter has
\(U'\) but the same V. Since \(h=2N-1\), the necessary condition
becomes
\[
 16N(a-\theta)+(l+2)(U+\beta V)=O(N^{-1+o(1)}).
\]
Subtract the primed equation from D times this equation:
\[
 D(l+2)U-(l'+2)U'+[D(l+2)-(l'+2)]V\beta
 =O(N^{-1+o(1)}).
\]
The bracket is odd because both multiplicities are odd. In
particular its absolute value is at least one; also V is bounded
away from zero since \(a\to\theta<1\).

Consequently
\[
 \beta_*=\frac{(l'+2)U'-D(l+2)U}
 {[D(l+2)-(l'+2)]V}
\]
has error \(O(N^{-1+o(1)})\). Its logarithmic height is
\(o(\log N)\) since all inputs have this bound in the fixed
field \(\mathbb Q(\sqrt2)\). As \(\beta>0\), eventually the
same height and error bounds hold for
\(\tau_*=a/(2v\beta_*)\) as an approximation to \(\tau\).
This again contradicts the one-logarithm lower bound above.
Thus the ratios of consecutive successful exponents tend to
infinity if there are infinitely many. In particular the count
of distinct successful exponents up to K is \(o(\log K)\):
for every fixed \(C>1\) the eventual gap ratio exceeds C, so
the upper limit of count divided by \(\log K\) is at most
\(1/\log C\). This counts scales, not the filters at each scale.

### At most one independent filter per scale

Keep the central start and the slow growth bounds above. For
any fixed \(\epsilon>0\), consider nonzero integer polynomials
satisfying
\[
 |E(P)|\le 4^{-h}\exp(-\epsilon T).
\]
Here we allow \(P(1)=0\). The odd-multiplicity and cubic
conditions above still apply: the only use of the denominator
estimate in deriving those conditions was to guarantee exponential
smallness relative to the beta moments. This follows directly
from the displayed inequality and the bounds on \(A(0),J_i\).

Two such polynomials at the same scale must eventually have
the same multiplicity l at \(1/2\). Indeed their linear coefficients
coincide by rational spacing. Subtract their cubic conditions
as in the preceding proof with \(D=1\). If \(l\ne l'\), the
bracket \(l-l'\) is a nonzero integer and the same contradiction
via the one-logarithm lower bound applies. This works for any
two sequences along a common infinite subsequence.

Now suppose two independent filters P and Q qualify at infinitely
many common scales. Use their common multiplicity l and take d
to be the larger degree. Write
\[
 u=2^d[y^l]P(1/2+y),\qquad v=2^d[y^l]Q(1/2+y).
\]
Both are nonzero integers of magnitude \(N^{o(1)}\). The filter
\(vP-uQ\) is nonzero by independence and has multiplicity
strictly larger than l. Its degree is at most d and its height
remains \(N^{o(1)}\). By linearity its integral has absolute
value at most \(4^{-h}\exp(-\epsilon T/2)\) eventually.
Comparing it to P at threshold \(\epsilon/2\) contradicts equal
multiplicity. Thus for any prescribed growth envelopes as above
the qualifying filters eventually span at most a rational line.

For successful filters with \(P(1)\ne0\), this applies since the
denominator bound gives the required absolute smallness for any
fixed \(0<\epsilon<2-\tfrac52\log2\). Thus there is at most
one primitive successful filter up to sign per sufficiently large
scale, and the number of such primitive filters counted with
their scales through exponent K is \(o(\log K)\).

### Finite lattice certificates for signed weights

At \(j=h=2N-1\) write \(m=d+1\), and assume integer weights
with \(|w_i|\le H,\ W=\sum_iw_i\ne0\). For \(T=4h+1\) take
all primes \(p>\max(\sqrt{T+2d},mH)\) through T satisfying
\[
 a=\lfloor T/p\rfloor,\quad u=T-ap,\quad
 (2h+1)\bmod p\le u,\quad u+2d<p-a .
\]
Then \(S=\prod p^{a+1}\) divides the denominator q of the
rational part by the common residue formula, since \(p>|W|\).
Use ball arithmetic to determine \(r_i=\lfloor S D_{j+i}\rfloor\).
The integer lattice with rows \((e_i,r_i)\) contains the vector
\((w,\sum_i w_i r_i)\). If \(q|E|\le1\), this nonzero vector has
squared norm at most \(mH^2+(1+mH)^2\) by the rounding error.

After a verified unimodular basis change, each squared
Gram-Schmidt length is the ratio of successive leading Gram
determinants (starting at 1). Every nonzero lattice vector has
norm at least the smallest such length, by projecting onto the
orthogonal direction of the last row with nonzero multiplier.
The script gamma_filter_lattice.py checks all these ratios by
integer comparisons. For \((N,d,H)=(32,4,2),(64,12,2)\) the
products S have 282 and 570 bits respectively and both boxes
are excluded. This finite test imposes no sign condition on P.

### Exact image with unrestricted integer weights

Write \(D_{j+i}=c\gamma-b_i\), \(0\le i\le d,\ d\ge1\),
with c independent of i at the endpoint. Let D be the least
common denominator of the rational parts, \(a_i=Db_i\), and
\(g=\gcd_{i>0}|a_i-a_0|\), positive by strict decrease of
the integral. For a weight sum W and integer rational part B,
the exact attainable pairs satisfy
\[
 DB\equiv a_0W\pmod g .
\]
Indeed eliminating the first weight leaves a linear combination
of the differences with arbitrary integer coefficients. Conversely
Bezout gives weights from any such congruence. Put
\(G=\gcd(D,g),\ S=g/G\). Minimality of D gives
\(\gcd(G,a_0)=1\), and all pairs are exactly
\[
 (W,B)=(Gv,b_*v+Su),\qquad
 b_*\equiv a_0(D/G)^{-1}\pmod S ,
\]
where the offset is zero for S=1. The image routine checks this
by integer Hermite reduction and recovers weights for both basis
vectors. At degree four and N=4,8,16, S is one and G has
1,5,33 bits respectively.

For S=1 the minimum absolute error at prescribed v is just
the distance of \(cGv\gamma\) to the integers. In particular
an unrestricted search for arbitrarily small nonzero errors at
one such scale is equivalent to irrationality itself: irrational
rotations give these errors by pigeonhole, while a rational
gamma has all nonzero errors bounded below by its reciprocal
denominator since c is integral. The image alone supplies no
independent nonvanishing proof.

In fact the equivalence holds for every step S: choosing
\(v=Sw\) gives all pairs \((GSw,Su)\) with integer w,u.
Arbitrarily small nonzero errors follow from irrationality by
approximating \(cGw\gamma\) by u, and the converse is unchanged.

### Nonnegative weights of unrestricted size

For nonnegative weights the image alone loses information.
Use the full lattice of integer vectors w satisfying
\(\sum_i a_iw_i=0\bmod D\), obtained by projecting the integer
kernel of \((a_0,\ldots,a_d,-D)\). It has index D by minimality
of the common denominator. Let \(M=2^{12N+4d}\) and compute
\(s_i=\lfloor M D_{j+i}\rfloor\) using interval arithmetic.
For nonnegative w,
\[
 M E(w)\ge\sum_i s_i w_i\ge\|(s_iw_i)_i\|_2 .
\]
If every squared Gram-Schmidt length of the scaled lattice after
unimodular reduction exceeds \(M^2\), then every nonzero such
combination with integral rational part exceeds one. This also
excludes \(qE(w)\le1\) for arbitrary nonnegative integer w by
applying the test to qw. The positive_certificate routine verifies
this at the central start for (N,d)=(4,4) and (32,12). The same
bound is inconclusive at (8,8) and (16,10); small lattice vectors
need not have nonnegative coordinates.

### Constructing positive witnesses

The two previously inconclusive boxes do contain positive
integer weights: verify_weights checks errors 0.564861 and
0.821874 (rounded) respectively at (8,8) and (16,10).

For a constructive sufficient criterion let R be the scaled
lattice row basis and \(t_i=\sum_j|R_{ji}|\). Round the row
\(tR^{-1}\) coordinatewise to the nearest integers, obtaining u.
Then \(t_i/2\le(uR)_i\le3t_i/2\), so \(w_i=(uR)_i/s_i\)
are positive integers and the rational part is integral. Since
\(s_i\ge1\) and \(MD_{j+i}<s_i+1\le2s_i\),
\[
 0<E(w)<3\sum_i t_i/M .
\]
The strict lower bound follows independently from the integral.
The routine rounded_positive verifies at N=16, degree 25:
\[
 0<1275986155045278813831124150652934116
 -2210588230073328161014753952001949696\,\gamma
 <2\cdot10^{-10}.
\]
The numerical upper bound was checked by interval arithmetic.
To obtain irrationality by this rounding criterion one would
need bases with \(\sum_i t_i/M\to0\) on an infinite sequence;
the finite computations do not give this.

For N=32 the call rounded_positive(5,48) produced a strictly
positive weight vector. Dividing the resulting integer linear
form by the gcd 10 gives \(0<A-B\gamma<6.1\cdot10^{-20}\),
checked separately with 768-bit ball arithmetic, where

    A = 226304297641650653161863208594051890016113230007102639968673705654622357
    B = 392061947383662693190720396626445424910488865628166688378670769175003136

Positivity survives division; no divisibility of the individual
weights by 10 is needed.

### A dual obstruction

Use the exact diagonal scaling \(e_i=D_{j+i}>0\), not its
integer flooring. Write \(\Lambda\) for the integer weights
with integral rational part and \(\mathcal L=\operatorname{diag}(e_i)
\Lambda\) in column convention. The dual is
\[
 \mathcal L^*=\operatorname{diag}(1/e_i)
 (\mathbb Z^{d+1}+\mathbb Z(b_0,\ldots,b_d)^t).
\]
Indeed the proposed unscaled dual pairs integrally with
\(\Lambda\), and modulo the integer lattice it has order D,
the index of \(\Lambda\). If \(Q\gamma\) is an integer for a
positive integer Q, the constant vector with all entries Q
belongs to the dual since \(Qe_i=Qc\gamma-Qb_i\).
In particular the shortest nonzero dual length is at most
\(Q\sqrt{d+1}\). Any full basis of the primal lattice has at
least one row (or column in column convention) of one-norm
at least \(1/Q\), by pairing with the constant vector. Thus
small determinant alone cannot justify the rounding argument.

### A rational simultaneous-residue criterion

At the central endpoint take \(m=d+1\) and
\(U=(k+2)/(16N^2 4^h)\), so \(0<e_i\le U\) by the positive
integral bound. With \(b_i=a_i/D\) in least common denominator
notation, define
\[
 R=\frac{\min_{0\ne v\in D\mathbb Z^m+\mathbb Z a}\|v\|_2}
 {DU\sqrt m}.
\]
Unbounded R along any choices of k and d implies irrationality.
Indeed if \(Q\gamma\) were integral for a positive integer Q,
the vector \(Dc(Q\gamma)\mathbf1-Qa\) would lie in this lattice,
with strictly positive coordinates \(DQe_i\le DQU\). Thus
\(R\le Q\). The test involves no numerical value of gamma:
apart from the trivial coordinate vectors the squared minimum
is obtained by minimizing the sum of squared centered residues
of \(ta_i\bmod D\) over \(1\le t<D\).

The dual_bound routine uses integer Hermite reduction on the
rows \(D I_m,a^t\), then verifies a unimodular reduction and
lower bounds the squared minimum by the least squared orthogonal
length. Its return value bounds \(mR^2\) from below. At
\((N,d)=(8,15),(16,25)\) these lower bounds exceed respectively
\(2^{11},2^{42}\). The estimates are finite, not asymptotic.

### A necessary dimension scale

Put \(T=4h+1=8N-3\). For any d the common denominator D obeys
\[
 \liminf_{N\to\infty}\frac{\log D}{T\log T}\ge\frac14.
\]
It suffices to use the first rational part alone. Fix
\(0<\alpha<1/2\). For every even \(2\le a\le T^\alpha\)
take primes in \(((T+a)/(a+1),T/a]\). Then \(a<p\),
\(T<p^2,\ u=T-ap<p-a\), and
\[
 (2h+1)\bmod p=(u+1)/2\le u
\]
since u is odd. The local block identity uses only these
inequalities, not boundedness of a: the falling-factorial
reduction and harmonic binomial sum still hold since \(a!a\)
is a unit. Thus each prime contributes exactly \(a+1\)
powers to the first denominator.

Here are details of the prime averaging. Fix \(0<\eta<\alpha\).
On \(T^{1-\alpha}<p\le T^{1-\eta}\) the fractional parts
of \(T/(2p)\) are equidistributed with weights \((\log p)/p\).
To see this, on each dyadic interval \(P<n\le 2P\) in this
range (allow truncation), put \(F=T/P\). For each fixed integer
\(r\ne0\), sum \(\Lambda(n)e^{2\pi i rT/(2n)}\).
Both F and P/F exceed fixed positive powers of T up to constants.

Use Vaughan's identity with \(B=P^{1/4}\), writing subscripts
for truncation at B and star for Dirichlet convolution:
\[
\Lambda=\Lambda_{\le B}+\mu_{\le B}*\log
 -\mu_{\le B}*\Lambda_{\le B}*1
 +(\mu_{>B}*1)*\Lambda_{>B}.
\]
The first term vanishes here. In the middle two sums fix the
outer variable \(b\le B^2\). The second derivative test in
the other variable gives \(O_r(\sqrt F+P/(b\sqrt F))\)
up to logarithms, also for a log weight by partial summation.
The outer coefficients are bounded by \(1+\log b\).
Thus the total saves a power over P.

For the last term split into dyadic variables of lengths
\(M\ge L\gg B,\ ML\asymp P\); coefficients are \(T^{o(1)}\)
by the divisor bound. Apply Cauchy in the longer variable
and expand the shorter sum. For a pair at distance \(q>0\)
the phase difference has second derivative of magnitude
\(\asymp_r Fq/(LM^2)\) on the common interval. Hence the
inner sum is \(O_r(\sqrt{Fq/L}+M\sqrt{L/(Fq)})\).
Including the diagonal and summing q, the squared bilinear
sum divided by \(P^2\) is at most
\[
 T^{o(1)}(1/L+\sqrt F/M+1/\sqrt F),
\]
again a power saving. Prime powers cost \(O(\sqrt P\log^2 P)\).
Partial summation for the factor \(1/p\), summation over
dyadic intervals and Weyl's criterion prove the assertion.
For related reciprocal sums see [Liu, Wu and Yang, Sections 2
and 4](https://arxiv.org/abs/2105.10844).

Even a corresponds to fractional part below \(1/2\). By the
prime number theorem and partial summation, these primes thus
have weight \(((\alpha-\eta)/2+o(1))\log T\). For each a,
the excluded interval \((T/(a+1),(T+a)/(a+1)]\) contains
at most one integer. Its total cost over all a is
\(O(T^{2\alpha-1}\log T)=o(1)\) in this weight.
Multiply by T, using \(a+1\ge T/p\), then let
\(\eta\downarrow0,\ \alpha\uparrow1/2\) to prove the bound.

The D residues of \(ta\bmod D\) (now a is the numerator
vector) are distinct because \(\gcd(D,a_1,\ldots,a_m)=1\).
Partition each axis of \([0,D)^m\) into
\(J=\lceil D^{1/m}\rceil-1\) equal parts. For D greater
than one, \(J^m<D\) and \(J\ge D^{1/m}/2\). Two residues
in one box give a nonzero lattice vector, so
\[
 R\le\frac{2}{U D^{1/m}},\qquad
 \log(1/U)=(\tfrac12\log 2+o(1))T .
\]
Consequently for \(m\le C\log T\) with fixed
\(0<C<1/(2\log 2)\), R tends to zero exponentially in T.
Along any sequence with \(N\to\infty,\ R\to\infty\),
\[
 \liminf\frac m{\log T}\ge\frac1{2\log 2}.
\]
This necessary condition supplies no lower bound on R.

### Retaining the denominator: a rank-two alternative

Set \(x_k=b_0/c\), \(A_k=|c|/U=2^{8N-5}N/(k+2)\).
The integral bound is strict, so \(0<x_k-\gamma<1/A_k\).
Instead of projecting away the multiplier, define
\[
 L_k^2=\min_{(p,q)\in\mathbb Z^2\setminus\{0\}}
 \left(q^2+A_k^2(p-qx_k)^2\right).
\]
This changes the lattice: an arbitrary large multiplier is no
longer free. If \(\gamma=P/Q\), then \(L_k<\sqrt2 Q\).
Conversely, along any bounded subsequence of minima the minimizing
pairs range over a finite set since \(x_k\) is bounded. A repeated
pair must have \(p=q\gamma\) by passage to the limit. Hence
\(\gamma\) is irrational iff \(L_k\to\infty\).

There is also a gap test. Choose primitive minimizing pairs
\((p_k,q_k)\) with positive q for large k (q zero costs at least
\(A_k\), whereas rounding \(x_k\) with q one costs less).
Then \(|p_k-q_k\gamma|\le\sqrt2 L_k/A_k\).
Whenever the pair changes, its determinant with the next pair
is a nonzero integer, so
\[
 1\le\sqrt2 L_k L_{k+1}(A_k^{-1}+A_{k+1}^{-1}).
\]
If the pair stabilizes, the rounding bound alone is insufficient,
but pigeonholing multiples of \(x_k\) up to
\(\lceil\sqrt{A_k}\rceil\) gives \(L_k=O(\sqrt{A_k})\),
forcing \(p_k=q_k\gamma\) in the limit. Thus irrationality
is equivalent to infinitely many changes, and would imply
\(\limsup\log L_k/\log A_k\ge1/3\) since
\(\log A_{k+1}/\log A_k\to2\).

The marked_minimum routine verifies a unimodular basis change
and \(2|x\cdot y|\le\min(\|x\|^2,\|y\|^2)\) for its two rows.
This certifies the shorter row: any nonzero integer combination
has squared norm at least the smaller squared norm times
\(i^2+j^2-|ij|\ge1\). At \(k=7\), exact arithmetic gives
\(2^{1024}\le L_7^2/2<2^{1025}\), excluding \(Q\le2^{512}\).
No finite computation establishes infinitely many changes.

### What local pole data and finite moments cannot detect

Fix any rational r, any \(0<\epsilon<1\), and \(d=o(T)\).
For all sufficiently large k one can replace the central block
\(b_0,\ldots,b_d\) by rationals \(b'_i\) with:

* exactly the same individual reduced denominators and all the
  same differences \(b'_i-b'_j=b_i-b_j\);
* at every prime with denominator exponent l, the same scaled
  numerator \(p^l b_i\bmod p^{\lceil(1-\epsilon)l\rceil}\);
* errors \(e'_i=cr-b'_i\) strictly between zero and U, given
  by the same moment kernels against a positive measure whose
  density relative to the original is \(1+O(e^{-T})\).

In fact the error changes can be made smaller than \(e^{-BT}\)
for any fixed \(B\ge 3\). Take a finite set of even integers
\(a\ge2\) so that, with \(s_a=\lfloor\epsilon(a+1)\rfloor\),
\[
 \sum_a\frac{s_a}{a(a+1)}>B+1.
\]
This is possible by divergence of the harmonic sum over even a.
Use the product M of \(p^{s_a}\) over the disjoint bands
\[
 (T+a+2d)/(a+1)<p\le T/a .
\]
The prime number theorem for these fixed bands gives
\(\log M>(B+1)T\) eventually. The common residue formula applies
to every i, so the denominator exponent is exactly \(a+1\).
Put \(b'_i=b_i+t/M\) with \(t=\lfloor Mc(r-\gamma)\rfloor\).
This proves the arithmetic assertions and gives
\(e'_i=e_i+\delta,\ 0\le\delta<1/M\), independently of i.

For the moment assertion let \(\mu\) be the pushforward of
\(d\rho/8\) by X. On \(I=[1/3,2/3]\) its density is bounded
below by a constant times \(N^{-2}\) by the Cauchy component
of the convolution (restrict the exponential kernel to
\([-1/N,1/N]\)). Put \(w(x)=x^h(1-x)^{h+1}\).
With ordinary Legendre polynomials define
\[
 K_d(x)=3\sum_{j=0}^d(2j+1)P_j(6x-3)P_j(3).
\]
By orthogonality \(\int_I f K_d\,dx=f(1)\) for degree at most d.
The three-term recurrence gives \(\sup_I|K_d|\le e^{O(d+1)}\)
by bounding both polynomial factors by \(7^j\).
Replace \(\mu\) on I by \(\mu+\delta K_d\,dx/w\).
Since \(w\ge3^{-2h-1}\) there, the relative perturbation is
\(O(e^{-T})\), and integrating \(wx^i\) adds exactly \(\delta\).
Finally \(e_i\le e_0\le(3/4)U\) for large h: for \(x\ge1/4\)
use \(1-x\le3/4\), and below it use \(x(1-x)\le3/16\).

Thus these data alone allow an eventually constant minimizing
fraction r: its primitive pair has bounded length, and any other
bounded minimizers would have to represent r by the finite-pair
argument. The construction does not preserve the exact Binet
measure or identities coupling the absolute levels across k.

Finite arithmetic check: at \(N=64,d=2,r=3/5,\epsilon=9/10\),
using all eligible even bands with \(p>\sqrt{T+2d}\) gives
24 primes and a 571-bit M. All three translated fractions have
the original denominators, the stated congruences and differences,
and errors strictly in \((0,U)\). This checks the arithmetic
only, not the asymptotic density estimate at this size.

### The exact link between successive levels

Write \(b_k=b_{0,k}\) here and put
\[
 H_k=c_{k+1}/c_k=2^{4N-1},\qquad
 z_k=b_{k+1}-H_k b_k=H_k e_{0,k}-e_{0,k+1}.
\]
In particular \(-U_{k+1}<z_k<(k+2)/(8N^2)\).
Preserving these exact rational links forces any translations
\(s_k=b'_k-b_k\) to satisfy \(s_k/c_k=s_{k+1}/c_{k+1}\).
The constant is rational, and is forced to be zero if the first
level is fixed. Thus the local construction cannot independently
translate the levels under this constraint. Even preserving the
links modulo one suffices for eventual exact equality when both
error sequences obey the stated bounds, since both links tend
to zero. In particular, the fractional parts of the links, not
their smallness, carry information lost in the local argument.

### A single integer divisibility test and its precision

For \(k\ge1\) put \(S_k=k!|c_k|\) and
\(n_k=\lfloor k!b_k+1/2\rfloor\). For \(k\ge2\) let
\(R_k=S_k/S_{k-1}=k\,2^{2^{k+1}-1}\). Then
\[
 \gamma\in\mathbb Q\quad\Longleftrightarrow\quad
 R_k\mid n_k\quad\text{for all sufficiently large }k.
\]
Indeed \(|n_k+S_k\gamma|\le1/2+k!U_k=1/2+o(1)\).
For rational gamma the denominator divides \((k-1)!\)
eventually, hence \(n_k=-S_k\gamma\) and divisibility follows.
Conversely when divisibility holds, \(n_k/R_k\) is an integer
within \((1/2+o(1))/R_k\) of \(-S_{k-1}\gamma\), hence must
equal \(n_{k-1}\) for large k by the triangle inequality.
Eventual divisibility now makes \(n_k/S_k\) eventually constant,
with limit \(-\gamma\). The carry_test routine finds failures
for k from 2 through 6, with respective 2-adic valuations of
the rounded integers \(2,0,0,0,0\).

Halving the modulus is not valid based on approximation bounds
alone. Consider the auxiliary number
\[
 y=\sum_{j=2}^\infty\frac{(-1)^j}{2S_{j-1}},\qquad
 m_k=S_k\sum_{j=2}^k\frac{(-1)^j}{2S_{j-1}} .
\]
These integers satisfy \(m_k=R_k m_{k-1}+(-1)^k R_k/2\).
The alternating tail gives
\[
 0<|S_k y-m_k|<
 1/2-1/(4R_{k+1}).
\]
Thus y is irrational (a rational would give integral \(S_k y\)
eventually), yet its nearest integers are always divisible by
\(R_k/2\). Even the strict one-sided error bounds survive:
choose rational substituted \(b_k^*\) with
\(0<-S_k y-k!b_k^*<\min(k!U_k,1/(4R_{k+1}))\).
Then the rounded integers are \(-m_k\). This is a counterexample
only to a deduction using the bounds, not to the full test or
to any claim exploiting the explicit Bernoulli sums.

### Exact classification at half the modulus

The actual Binet error selects a direction at near ties. Put
\(E_k=k!e_{0,k}\). Then
\[
 E_k=o(1),\qquad R_{k+1}E_k\longrightarrow\infty.
\]
Indeed the pushforward density of \(\rho/8\) is \(\gg N^{-2}\)
on \([1/3,2/3]\) as above. On \(|x-1/2|\le1/(8\sqrt h)\),
\(x^h(1-x)^{h+1}\gg4^{-h}\) since
\((1-1/(16h))^h\ge15/16\). Thus
\(R_{k+1}E_k\gg (k+1)!/N^{5/2}\to\infty\), whereas
\(k!U_k\to0\).

The following are equivalent:

1. \(R_k/2\mid n_k\) for all sufficiently large k.
2. For some rational r and digits \(d_j\in\{0,1\}\),
   \[
   -\gamma=r+\sum_{j\ge1}\frac{d_j}{2S_j}.
   \]

For the forward implication \(n_{k+1}/R_{k+1}\) is a half
integer (including integers), and differs from \(-S_k\gamma\)
by at most \((1/2+E_{k+1})/R_{k+1}=o(E_k)\). Hence
\(k!b_k\) lies strictly below this half integer by less than
\(1/2\). Rounding therefore gives exactly
\[
 n_{k+1}/R_{k+1}=n_k+d_k/2,\quad d_k\in\{0,1\}.
\]
Divide by \(S_k\) and telescope. Conversely multiply the series
by \(S_k\). Its rational part and all terms with \(j<k\)
sum to an integer for large k. The remaining part is
\(d_k/2+O(1/R_{k+1})\). Subtracting \(E_k\) before rounding
returns exactly that integer, giving the same recurrence.

The sum is irrational if infinitely many digits are one:
at such k the scaled tail lies in \([1/2,3/4)\) for large k,
impossible for a rational with denominator dividing \(k!\).
In that case, if infinitely many digits are also zero, truncating
before a zero at k gives a rational of denominator at most
\(2S_{k-1}\) (eventually including r) with strictly positive
absolute error at most \(1/S_{k+1}\). As
\(\log S_{k+1}/\log S_{k-1}\to4\), the irrationality exponent
is at least four. The only other infinite case is a rational
translate of the all-ones series. None of this establishes the
eventual half-modulus condition for gamma.

One can repair the test by bracketing. Define
\(n_k^+=\lfloor k!(b_k+2U_k)+1/2\rfloor\).
Eventual divisibility of **both** rounded integers by \(R_k/2\)
is equivalent to rationality. Necessity follows by factorial
clearing and \(2k!U_k=o(1)\). Conversely their difference is
zero or one, hence eventually zero under joint divisibility.
In the forward argument above the lower input is below
\(n_{k+1}/R_{k+1}\) by \(E_k+o(E_k)\); the upper input is
strictly above it since \(E_k\le k!U_k\). Thus a nonintegral
half integer would give different roundings, forcing all late
digits to be zero. The factor two avoids any need for a lower
bound on the slack \(U_k-e_{0,k}\).

### Exact dyadic denominator before rounding

At the central endpoint, for every \(k\ge1\),
\[
 v_2(b_k)=v_2(k)-k-2,\qquad
 v_2(k!b_k)=v_2(k)-s_2(k)-2,
\]
where \(s_2\) counts binary ones. Write \(P(t)=\sum p_l t^l\)
as in the prime block calculation. Since
\(F_X=\exp(4X\operatorname{atanh}w)\), up to sign
\[
 p_l=\frac{4^{2l}}{(2l+1)!}
 [w^{4h+1}](1-w^2)^h(\operatorname{atanh}w)^{2l+1}.
\]
The bracket is 2-integral, so \(v_2(p_l)\ge2l+s_2(l)\)
by the factorial valuation. Equality holds at \(l=2N\):
modulo two replace atanh by \(w/(1-w^2)\), giving
\([y^{2N-2}](1-y)^{-2N-2}=\binom{4N-1}{2N-2}\),
odd since \(4N\) is a power of two.

The divided difference contributes, up to sign, terms
\[
 p_l(-N^2)^{l-i}\frac{|B_{2i}|}{2i}
 (k+1-k/4^i),\qquad 1\le i\le l\le4N-2.
\]
Using \(v_2(B_{2i})=-1\), their valuations are at least
\[
 2(k+1)(l-i)+s_2(l)-2-v_2(i)+\min(v_2(k),2i).
\]
Off the diagonal this exceeds \(v_2(k)-k-2\) because
\(v_2(i)\le k+1\). On the diagonal if \(2i\le v_2(k)\)
the bound is nonnegative. Otherwise it exceeds the target
unless \(v_2(i)=k+1\), possible only at \(i=2N\).
There all bounds are equalities. The harmonic term has valuation
at least \(4N-5-2k\), also strictly larger. This proves the
first identity by uniqueness of the minimum, and the second
by Legendre's formula.

In particular \(v_2(z_k)=v_2(k+1)-k-3\): the term
\(H_k b_k\) is 2-integral. This exact denominator does not
give the low bits of the rounded integer. Writing \(k!b_k=A/D\)
in lowest terms with \(D>0\), set \(u=A-Dn_k\). Then
\(-D/2\le u<D/2\), and for any \(t\ge0\)
\[
 2^t\mid n_k\iff A\equiv u\pmod{2^{t+v_2(D)}}.
\]
Knowing the valuation alone leaves the centered residue u
undetermined. In particular the dyadic pole in the rational
input is not an obstruction to divisibility after rounding.

### Three surviving terms modulo eight

In fact \(2^{k+2}b_k/k\equiv3\pmod8\) for all \(k\ge1\).
For \(k\ge3\) the previous bounds discard the harmonic and
off-diagonal terms after normalization. On the diagonal the
part from \(k+1\) has normalized valuation at least
\(k-v_2(k)+s_2(i)+2i-v_2(i)\ge3\).
The remaining term, with signs from the divided difference
and Bernoulli number included, is
\[
 2^{k+s_2(i)-v_2(i)}
 \frac{2B_{2i}\,A_i}{\mathrm{odd}(i)\,\mathrm{odd}((2i+1)!)},
\quad
 A_i=[y^{4N-2-i}](1-y)^{2N-1}L(y)^{2i+1},
\quad L(y)=\sum_{j\ge0}\frac{y^j}{2j+1}.
\]
Here odd removes the power of two. Only \(i=N/2,N,2N,3N\)
can have displayed exponent below three. For \(N/2\) the
coefficient is even since modulo two the product is the
polynomial \((1-y)^{N-2}\) of insufficient degree.

For the other three indices \(((1-y)L)^{2i}=1\bmod8\)
by repeated squaring. Since \(1/(2j+1)\equiv2j+1\bmod8\),
putting \(m=4N-2-i\) gives
\[
 A_i\equiv\binom{2N+i-1}{m}+2\binom{2N+i-1}{m-1}\pmod8.
\]
Thus \(A_N=1\bmod4\) by the last two entries before the end
of row \(3N-1\), and \(A_{3N}=1\bmod2\) by the binary digits
of \(5N-1\) and \(N-2\). For \(i=2N\) use
\(\binom{4N-1}r=(-1)^r\prod_{j=1}^r(1-4N/j)\).
For \(r=2N-2,2N-3\) only \(j=N\) matters modulo eight,
so \(A_{2N}\equiv-3+6=3\bmod8\).

For \(n=2N,4N\), Faulhaber's formula gives
\(\sum_{a=0}^7 a^n\equiv8B_n\bmod32\):
the quadratic term vanishes and terms of degree \(j\ge3\)
in 8 have valuation at least \(3j-v_2(j)-1\).
Each odd summand is one modulo 32 by repeated squaring,
so \(2B_n\equiv1\bmod8\). Also the odd part of
\((n+1)!\) is three modulo eight: remove the factor \(n+1\),
then halve recursively, using that each block of four successive
odd factors has product one modulo eight and stopping at \(4!\).
Hence the contributions at \(N,2N,3N\) are respectively
\(2/3,3/3,4\) modulo eight, totaling three. Direct substitution
for \(k=1,2\) gives the same residue.

### How much dyadic precision can coexist with arbitrary parity?

Fix \(0<\epsilon<1\) and \(0<\beta<\epsilon/4\).
Set \(J_k=\lfloor\beta T\log_2 T\rfloor\). For any prescribed
binary sequence \(d_k\) there is a single real target r and
rational substitutes \(b'_k\) for all sufficiently large k with
\[
 \operatorname{den}(b'_k)=\operatorname{den}(b_k),\qquad
 v_2(b'_k-b_k)\ge J_k,\qquad
 \lfloor k!b'_k+1/2\rfloor\equiv d_k\pmod2.
\]
The errors \(c_k r-b'_k\) differ from the central Binet errors
by \(o(e^{-BT})\) for every fixed B. At each odd denominator
prime of exponent l, the scaled numerator is unchanged modulo
\(p^{\lceil(1-\epsilon)l\rceil}\).

Take \(r=3/5-\sum_{j\ge2}d_j/S_j\). After scaling by \(-S_k\)
the initial rational term and all earlier terms are even integers
eventually. The tail after the current digit is \(O(1/R_{k+1})\).
Thus r is irrational if infinitely many digits are one, since
for rational r the scaled value is eventually an even integer.

Use the even bands in the necessary dimension proof, with
\(T^{1-\alpha}<p\le T^{1-\eta}\) and
\(0<\eta<\alpha<1/2\) chosen so that
\(\epsilon(\alpha-\eta)/2>\beta\). Form M from these primes
with exponents \(\lfloor\epsilon(a+1)\rfloor\), excluding the
same boundary intervals. The weighted estimate there gives
\[
 \log M\ge(\epsilon(\alpha-\eta)/2+o(1))T\log T
\]
since \(a+1\ge T/p\) and rounding costs at most \(O(T)\)
by the prime number theorem. With \(s=2^{J_k}/M\) put
\[
 b'_k=b_k+s\lfloor c_k(r-\gamma)/s\rfloor.
\]
The error increases by less than s, which decays faster than
every \(e^{-BT}\). The lower and upper central error bounds
therefore persist, and \(k!b'_k=-S_k r+o(1)\) proves the parity
claim. The denominator assertions follow from \(v_p(M)<a+1\)
at each selected prime. The same construction preserves the
dyadic link congruences to precision \(J_k\), since
\(z'_k-z_k=(b'_{k+1}-b_{k+1})-H_k(b'_k-b_k)\).
It changes the exact real links and does not enforce the
Bernoulli formula. The zero digits even give eventual full
divisibility by \(R_k\), whereas all ones give eventual failure.

The separate single-level check parity_controls at \(N=64\)
uses \(s=2^{256}/M\) with a 682-bit M and exponent a at each
eligible prime. It verifies opposite parities for targets
\(c_k(3/5)+d/k!\) with errors in \([U/2,3U/4)\).
