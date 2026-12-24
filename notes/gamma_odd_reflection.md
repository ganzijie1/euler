# Odd zeta truncations and reflection

For real \(0<z<1\) put
\[
 A_N(z)=2\sum_{j=1}^N\frac{\zeta(2j+1)}{2j+1}z^{2j+1},
 \qquad A(z)=\lim_N A_N(z).
\]
The Euler product for Gamma, by subtraction of the two log series,
gives \(A(z)=\log(\Gamma(1-z)/\Gamma(1+z))-2\gamma z\).
Using only \(\Gamma(1+x)=x\Gamma(x)\) now yields
\[
 A(z)+A(1-z)=-\log(z(1-z))-2\gamma.
\]
Thus \(B_N(z)=z(1-z)\exp(A_N(z)+A_N(1-z))\) increases to
the same value \(e^{-2\gamma}\) at every point. In particular
\(A(1/2)=\log 2-\gamma\).

**Finite rank, conditional.** Use the differential rank statement
over the field F of abelian periods and multiple zeta values in
[Long and Le Blanc, v1](https://hexagonmath.org/2612.01535v1),
and assume the rational linear independence of 1 and the odd
zeta values of weight at least three. These are inputs, not verified
here. For distinct rational \(0<z_i\le1/2\), \(i=1,\ldots,h\),
the numbers \(e,B_N(z_1),\ldots,B_N(z_h)\) are algebraically
independent over F for \(N\ge 2h\).

Indeed the rows of coefficients of the odd zetas are given, up
to nonzero column factors, by the values of
\(P_{2j+1}(t)=z^{2j+1}+(1-z)^{2j+1}\) at \(t=z(1-z)\).
The recurrence \(P_m=P_{m-1}-tP_{m-2}\) starts at 2,1.
Each odd polynomial has degree j and leading coefficient
\((-1)^j(2j+1)\). For \(N\ge2h\) a row dependence would annihilate the first 2h
moments of the distinct positive nodes \(z_i^2,(1-z_i)^2\)
with weights proportional to their positive three-halves powers.
Combine the duplicate at 1/2; Vandermonde forces all weights zero.
The real arguments together with 1 are then independent modulo
\(2\pi i\mathbb Q\). They lie in F, so their differentials over
F vanish and the asserted rank is the rank of the logarithmic
differentials of their exponentials.

**Limit obstruction.** Even without any arithmetic hypotheses all
the B coordinates coincide in the limit. Hence preserving the full
finite rank under convergence is false for h at least two under the
stated inputs. Only multiplicative independence of e and the single
remaining B is needed: \(e^a B^b=1\) iff \(a=2b\gamma\) for integers
a,b. No such independence is proved by the finite calculation.

## Removing logs with positive rational coefficients

Let \(P_j(t)=z^j+(1-z)^j,\ t=z(1-z)\), and
\(S(t)=\sum_{j\ge3,\ j\ {\rm odd}} P_j(t)\zeta(j)/j
=-\tfrac12\log t-\gamma\). For any integer \(m\ge1\) put
\(t_r=r/(4(r+1))\). Telescoping gives
\(2\sum_{r=m}^{2m-1}(S(t_r)-S(1/4))=\log 2\). Therefore
\[
 \gamma=\sum_{j\ge3,\ j\ {\rm odd}} C_{m,j}\zeta(j)/j,\qquad
 C_{m,j}=2^{1-j}\left(2\sum_{h=1}^{(j-1)/2}
 {j\choose 2h}\sum_{r=m}^{2m-1}(r+1)^{-h}-1\right).
\]
This uses the binomial expansion at \(z=(1+1/\sqrt{r+1})/2\).
The h=1 contribution inside parentheses before subtracting 1
is at least \({j\choose2}\), so all coefficients are positive.
For the tail starting at odd J, with
\(\rho=(1+1/\sqrt{m+1})/2\), the bound
\[
 0<\mathrm{tail}\le 8m\rho^J/[J(1-\rho^2)]
\]
follows from \(C_{m,j}\le4m\rho^j\) and \(\zeta(j)<2\).
The base approaches 1/2, but at fixed j the rational coefficients
approach \(2^{1-j}(j(j-1)\log 2-1)\), so passing to the
coefficientwise limit reintroduces the log.

For m=1 and m=2 the two infinite sums coincide, while their
finite coefficient rows are independent already at j=3,5.
Thus even log-free positive coefficients do not by themselves
transfer finite linear independence to the limit.

## Exact moment inversion and its divergence

Put \(u_j=2^{1-j}\zeta(j)/j\) for odd \(j\ge3\).
Taking coefficients of \(x^{2h}\) in
\(S((1-x^2)/4)=\log 2-\gamma-\tfrac12\log(1-x^2)\)
gives for every positive h
\[
 \sum_{j\ge3,\ j\ {\rm odd}}\binom{j}{2h}u_j=1/(2h).
\]
The expansion is absolutely convergent on compact subdisks of
\(|x|<1\). In particular every positive-order moment is rational.

The unique combination of the first N moment equations matching
the first N terms of \(\sum u_j\) has coefficients determined by
\(\sum_{h=1}^r\binom{2r+1}{2h}c_h=1\) for \(1\le r\le N\).
The diagonal is \(2r+1\). Multiplication by the sinh series yields
\[
 C(t)=\sum_{h\ge1}c_h t^{2h}/(2h)!=1-t/\sinh t.
\]
The nearest poles at \(t=\pm i\pi\) have residues \(t\) evaluated
at the poles. Subtract their principal parts; the remainder is
analytic in \(|t|<2\pi\). Hence
\[
 c_h/(2h)!=2(-1)^{h+1}\pi^{-2h}+O((3\pi/2)^{-2h}).
\]
Thus the rational sums \(\sum_{h=1}^N c_h/(2h)\) diverge.
For the log-free gamma row above the inverse coefficients are
\(2\sum_{r=m}^{2m-1}(r+1)^{-h}-c_h\); the first component gives
a convergent sum and cannot repair factorial divergence.

There is a valid integral in place of the divergent inversion:
\[
 \int_0^\infty e^{-t}C(t)\frac{dt}{t}=\log 2-\gamma .
\]
Indeed with lower cutoff b the integral is
\(\int_b^\infty e^{-t}dt/t+\log(1-e^{-2b})\).
Integrating by parts using \(\Gamma'(1)=-\gamma\) gives the
first term as \(-\gamma-\log b+o(1)\). The integral therefore
returns the original constant, not a rational approximation
with an arithmetic error bound.

## Exact null directions even with a prescribed finite prefix

For any integer \(d\ge1\) define
\[
 G_d(z)=\frac{\int_0^z\sin^{2d}(\pi t/2)\,dt}
                  {\int_0^1\sin^{2d}(\pi t/2)\,dt}.
\]
This odd entire function starts at degree \(2d+1\). Its derivative
is even about 1, so \(G_d(1+x)+G_d(1-x)=2\). Consequently the
Taylor coefficients \(v_j=[z^j]G_d\) satisfy
\[
 \sum_j v_j=1,\qquad
 \sum_j\binom{j}{2h}v_j=0\quad(h\ge1).
\]
The sums converge absolutely. For any fixed R>2 Cauchy's bound
gives \(v_j=O_{d,R}(R^{-j})\), whereas \(u_j\ge2^{1-j}/j\).
Thus \(\sup_j |v_j|/u_j\) over odd j at least three is finite.
For all sufficiently small real s the modified sequence
\(u'_j=u_j+s v_j\) stays positive, agrees through degree 2d,
and has exactly the same positive-order moments.

It even satisfies every log-free row simultaneously, with the
target changed from gamma to \(\gamma-s\): the nonconstant part
in each row cancels by the zero moments and the constant part
subtracts s. The interchange follows from entire convergence at
2. Thus both rational and irrational targets occur for the same
moment data and any fixed finite prefix. The modified coefficients
need not come from a Dirichlet series for zeta.

This also precludes a particular convergence argument. If finite
linear combinations \(p_N(j)\) of the positive-order binomial
weights tend pointwise to 1 on odd j at least three, there can be
no common majorant summable against \(u_j\): it would also be
summable against \(|v_j|\), forcing \(0=\sum v_j=1\) in the limit.

## Uniqueness with a common Dirichlet series

Now require \(u'_j=2^{1-j}\sum_{n\ge1}a_n n^{-j}/j\), where
\(\sum |a_n|/n^3<\infty\). Under this restriction the same
positive-order moments force every \(a_n=1\).

Indeed let \(G(z)=\sum_{j\ge3,\ j\ {\rm odd}}(u'_j-u_j)z^j\).
It is analytic for \(|z|<2\). The vanishing even derivatives
of positive order at 1 imply \(G'(1+x)=G'(1-x)\) near zero.
Summing the geometric series gives the meromorphic continuation
\[
 G'(z)=\sum_{n\ge1}(a_n-1)\frac{z^2}{n(4n^2-z^2)} .
\]
Convergence is locally uniform off the possible poles by the
weighted absolute summability. By analytic continuation the
reflection about 1 holds meromorphically, and evenness about 0
then implies period 2. Regularity at zero excludes a pole at
any \(2n\), where the residue would be \(1-a_n\). This proves
uniqueness, but does not give arithmetic information about G's
unperturbed counterpart at 1.

## Sharp recovery from a single moment

For the Dirichlet model, the h-th positive moment, multiplied by
2h, is
\[
 \sum_{n\ge1}a_n w_n,\qquad
 w_n=(2n-1)^{-2h}-(2n+1)^{-2h}.
\]
Indeed the generating function contribution of index n is
\(\log((2n+z)/(2n-z))-z/n\); expand at z=1. The original
normalized moment is 1 by telescoping.

Assume \(a_n\in\{0,1,2\}\). This one equality forces exactly the
initial run \(a_1=\cdots=a_M=1\), where M is the largest n with
\[
 (2n+1)^{2h}>2(2n-1)^{2h}.
\]
At the first differing index the discrepancy has magnitude \(w_n\),
and the entire later tail can contribute at most
\(T_n=(2n+1)^{-2h}\). The displayed inequality says \(w_n>T_n\).
Conversely set \(a_{M+1}=2\) and cancel its excess by a subset of
the later weights, setting the selected coefficients to zero and
all other coefficients to one. Such a subset exists: the required
amount is at most the remaining total, and at every subsequent n
one has \(w_n\le T_n\). Subtract \(w_n\) whenever the outstanding
amount exceeds \(T_n\); the residual stays between zero and
\(T_n\), hence tends to zero.

The cutoff is \(M=2h/\log 2+O(1)\); for h=100 it is 288.
The corresponding uncertainty in the unweighted sum is bounded by
\[
 \sum_{n>M}\left(\log\frac{2n+1}{2n-1}-1/n\right)
 \le\sum_{n>M}\frac1{9n^3}\le\frac1{18M^2},
\]
by bounding the odd log series from degree three by a geometric
series. Thus the discrete prefix estimate alone gives only a
polynomial accuracy guarantee for \(\log 2-\gamma\); it supplies
no exclusion of a rational gamma.

## Joint moments: quadratic prefix

In the same three-digit model impose the first H moments. Put
\(d=\lfloor(H-1)/2\rfloor\) and \(M=2(d+1)^2\). Then all
coefficients through M equal one. Indeed suppose the first
discrepancy occurs at \(n\le M\), and write \(x_i=(2i-1)^{-2}\).
For every polynomial F of degree at most H with zero constant term,
the discrepancies annihilate \(F(x_i)-F(x_{i+1})\) upon summation.
Take \(F(x)=\int_0^{x/x_{n+1}}K(t)^2\,dt\), where
\[
 K(t)=\frac{\sum_{j=0}^d(2j+1)P_j(2t-1)}{(d+1)^2}
\]
and here P denotes the ordinary Legendre polynomials. Orthogonality
gives \(\int_0^1K^2=1/(d+1)^2\); for \(t\ge1\), \(K(t)\ge1\)
by the nonnegative expansion of shifted Legendre polynomials at 1.
Thus the first discrepancy contributes in magnitude at least
\(8n/(2n-1)^2>2/n\ge1/(d+1)^2\), exceeding the entire later
tail by monotonicity. For H=100 this gives M=5000.

## Inversion after peeling the prefix

Write \(g_i=\log((2i+1)/(2i-1))-1/i\). The earlier integral gives
\[
 g_i=\int_0^\infty e^{-2it}\,2\sinh(t) C(t)\,dt/t
\]
where i is a positive integer index. Replacing C by its Taylor
polynomial through degree 2H yields
\(\sum_{h=1}^H c_h(x_i^h-x_{i+1}^h)/(2h)\).
The pointwise Taylor error for real \(t\ge0\) is at most
\((H+2)t^{2H+2}\): on the unit circle
\(|\sinh(t)/t-1|\le\sinh(1)-1<1/2\), so C has modulus below one.
Cauchy's coefficient bound gives a geometric tail for \(t\le1/2\);
for \(1/2<t<1\) use instead the same coefficient argument on
radius 3/2, where \(\sinh(3/2)/(3/2)-1<1/2\).
For \(t\ge1\) bound each polynomial term and use \(0\le C(t)\le1\).

Since \(2\sinh(t)\sum_{i>M}e^{-2it}=e^{-(2M+1)t}\), the moment
conditions and the forced prefix give
\[
 \left|\sum_i a_i g_i-\log(2M+1)+H_M-
 \sum_{h=1}^H \frac{c_h}{2h(2M+1)^{2h}}\right|
 \le \frac{2(H+2)(2H+1)!}{(2M+1)^{2H+2}} .
\]
Here \(H_M\) is the harmonic number. For the genuine sequence
replace the leading 2 on the right by 1, and rearrange to approximate
gamma by \(H_M-\log(M+1/2)-\sum_h c_h/(2h(2M+1)^{2h})\).
The error bound has log \(-2H\log H+O(H)\), but the logarithm
remains and even the harmonic denominator has log of order M:
each prime between M/2 and M occurs in it by the unique multiple
argument. This estimate alone does not yield a small integer form.

## Mixed log cancellation and a surviving prime band

Pure midpoint samples cannot cancel all logs while retaining gamma:
if a rational linear combination of \(\log(d/2)\) for odd d
vanishes, clear denominators, exponentiate and take the 2-adic
valuation. The sum of the coefficients must vanish.

Instead take \(d=3^k,\ N=2^\ell\) the least power of two at least
\(2d\), and \(H=\lfloor\sqrt d\rfloor\). Define
\[
 A(s)=H_{(s-1)/2}-\sum_{h=1}^H c_h/(2h s^{2h}),\qquad
 B(N)=H_N-1/(2N)+\sum_{h=1}^H B_{2h}/(2h N^{2h}).
\]
These approximate \(\gamma+\log(s/2)\) and \(\gamma+\log N\).
Thus the rational
\[
 X_k=\frac{\ell((k+1)A(d)-kA(3d))+B(N)}{\ell+1}
\]
cancels all logs. Nevertheless for its reduced denominator q,
\(q|X_k-\gamma|\to\infty\).

First every prime \(3N/4<p\le N\) eventually divides q. Both
midpoint harmonic indices are below this band. The recursions
for c and the Bernoulli numbers divide only by integers at most
2H+1, and the sample bases have no prime factors above 3.
The single term \(1/p\) from the final harmonic sum survives.
Hence \(\log q\ge N/4+o(N)\) by the prime number theorem.

For a matching error estimate let \(m=2H+2\). The integral for
the midpoint error is the Laplace integral of the Taylor remainder
of C divided by t, with kernel \(e^{-st}\). Its first omitted
contribution is
\[
 (c_{H+1}/m!) (m-1)!/s^m .
\]
On \(0\le t\le1\) the remaining integrand before the exponential
is \(O(t^{m+1}/\pi^{m+2})\) by the pole estimate above. Its integral
is smaller in relative size by \(O(m^2/s^2)\). On \(t\ge1\)
the same remainder before the exponential is bounded by
\((H+3)t^m\), so the integral is \(O((H+3)e^{-s}/(s-m))\)
using \(\log t\le t-1\). This is negligible for both s=d and
s=3d. Thus the second midpoint error is smaller by a factor
\((1+o(1))3^{-m}\). The ordinary Binet error is at most
\(2\zeta(m)(m-1)!/(2\pi N)^m\), also negligible relative to
the first midpoint error. Consequently
\[
 |X_k-\gamma|\sim
 \frac{\ell(k+1)}{\ell+1}\frac{2(m-1)!}{(\pi d)^m}.
\]
Its log is \(-O(\sqrt d\log d)\), proving the stated divergence.
This excludes only this specific choice of scales and orders.

## Uniform obstruction for every common order

In fact with the same bases and weights,
\[
 \inf_{H\ge1}q_{k,H}|X_{k,H}-\gamma|\longrightarrow\infty ,
\]
where q is always the reduced denominator. The order H is common
to all three truncations. Define the positive Binet remainder
\[
 E_H(x)=2\int_0^\infty
 \frac{t(t/x)^{2H}}{(x^2+t^2)(e^{2\pi t}-1)}\,dt .
\]
For the ordinary approximation its absolute error is \(E_H(x)\);
for the midpoint s it is \(E_H(s/2)-2E_H(s)\).
Indeed the digamma duplication identity at s/2 gives
\(\psi((s+1)/2)=2\psi(s)-\psi(s/2)-2\log2\);
the half terms cancel and \(c_h=(2^{2h}-2)B_{2h}\) by the
generating series. Since \(E_H(cx)\le c^{-2H}E_H(x)\) for
\(c\ge1\), the first midpoint error is at least \(E_H(d/2)/2\).
The other two absolute errors are at most \(E_H(d/2)/9\)
and \(E_H(d/2)/16\), respectively. Thus the reverse triangle
inequality gives \(|X_{k,H}-\gamma|\ge E_H(d/2)/8\).

For \(1\le H\le d^2\) the last ordinary Bernoulli term is
the unique term of lowest 2-adic valuation in the numerator
before division by \(\ell+1\). Its denominator exponent is
\(2H\ell+1+v_2(2H)\) since \(v_2(B_{2h})=-1\).
Earlier ordinary terms lose at least \(2\ell\) in the base power,
and \(2h<2d^2<N^2\) gives \(v_2(2h)<2\ell\). The midpoint
coefficients are 2-integral before division by \(2h\), their
bases odd, and harmonic and half terms cost at most \(\ell+1\).
Consequently \(q_{k,H}\ge N^{2H}\).

Restricting the integral to \(1\le t\le2\) gives
\(E_H(d/2)\gg d^{-2}(2/d)^{2H}\) with an absolute constant.
For \(\log d\le H\le d^2\) (natural logs) the product in question
is therefore at least a constant times \(d^{-2}16^H\), tending
uniformly to infinity. For \(H<\log d\) the earlier prime band
still survives uniformly and contributes \(\exp(N/4+o(N))\)
against a loss of at most \(\exp(O(\log^2 d))\).
Finally for \(H>d^2\) restrict the integral to \([d,d+1]\):
\(E_H(d/2)\gg d^{-1}4^H e^{-2\pi d}\), already divergent
without any denominator estimate. This exhausts all common orders.
