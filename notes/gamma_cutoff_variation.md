# Variation of the zeta cutoff in quadratic moment combinations

We use the rational approximants in
[the mixed moment calculation](gamma_mixed_moments.md#quadratic-combinations-in-a-fixed-window).
Here the positions of the cutoff relative to primes are retained.

## A finite-field counting lemma

Fix integers \(K\ge2,D\ge1\). Set
\[
 S_k(r)=\sum_{a=1}^r a^{-k}\in\mathbb F_p,\quad
 S(r)=(S_2(r),\ldots,S_K(r)),\qquad 0\le r<p .
\]
Let \(P(X,Y)\ne0\) over this field have degree at most E in X
and total degree at most D in Y. Order all Y monomials of degree
at most D by graded lexicographic order, starting with 1. If
the leading monomial has position at most m (starting at one),
then the number of r with \(P(r,S(r))=0\) is
\[
 \ll_{K,D} p\left((E+1)/p\right)^{\delta_m},
 \qquad \delta_m=(2^m-1)^{-1}.
\]

For m equal to one use the polynomial root bound. Otherwise
one may assume \(p>D,\ E<p\), the remaining range being trivial
after enlarging the constant. Suppose the actual leading
monomial has positive degree, with coefficient \(A(X)\).
For \(1\le t<p\) write
\(R_{t,k}(X)=\sum_{a=1}^t(X+a)^{-k}\). The polynomial
\[
 Q_t=\prod_{a=1}^t(X+a)^{KD}
 \big(A(X)P(X+t,Y+R_t(X))-A(X+t)P(X,Y)\big)
\]
has strictly smaller leading Y monomial and X degree at most
\(2E+KDt\).

It cannot vanish identically. Otherwise \(P/A\) is invariant
under the displayed shift, so the coefficients of its highest
homogeneous Y part B are constant. Indeed each is invariant
under \(X\mapsto X+t\) and has denominator and numerator
degrees below p. A finite pole would give at least p poles,
and a polynomial of positive degree below p cannot be periodic
by comparison of its leading difference. Iterating the shift
p times now gives invariance under translation in Y alone by
\[
 V_k(X)=t\sum_{a\in\mathbb F_p}(X+a)^{-k}.
\]
Each residue occurs t times in the p blocks. Comparing the
next homogeneous degree yields \(\sum_k V_k\partial_k B=0\).
The different leading pole orders at zero force every such
partial derivative to vanish. This contradicts \(0<\deg B<p\).

For consecutive zeros at distance \(t\) in the ordered list of
all zeros, the earlier zero is a zero of \(Q_t(r,S(r))\).
There is no wrap across p. For \(1\le H<p\), at most \(p/H\)
gaps exceed H. With \(\delta=\delta_{m-1}\), induction thus
bounds the count by
\[
 1+p/H+O_{K,D}\big(Hp((E+1)H/p)^\delta\big).
\]
Taking \(H=\lfloor(p/(E+1))^{\delta/(2+\delta)}\rfloor\)
proves the assertion, since \(\delta/(2+\delta)=\delta_m\).

## Valuations for typical cutoffs

Fix a nonzero rational q and an integer \(d\ge1\). Take
\(X\to\infty\), \(n=n(X)\to\infty\) with \(n\log n=o(X)\).
Fix nonzero integer weight vectors \(w=w(X)\) in dimension
\(d+1\) with log height \(o(X)\). Use this same n and w for
all integers \(X\le M\le2X\). Write
\[
 Y_M=\sum_{i=0}^d w_i H^*_{n-i,M}(q)H^*_{n+i,M}(q),
\]
where \(H^*_{j,M}\) is the zeta coefficient truncated at M
minus the alternating sum for \(A_j\) through \(n+d\) terms.
For all but \(o(X)\) of these M,
\[
 \log\operatorname{den}(Y_M)\ge(1-o(1))n M .
\]
In fact for almost the entire prime weight in \(M/2<p\le M\)
one gets the exact exponent \(2n-l\), with the same
\(0\le l\le2d\) for all those primes and cutoffs.

To prove this put \(E_k=\sum_{j=0}^k(-1)^j/j!\). Use formal
coefficients \(c_0=1,c_1=q,c_2,\ldots,c_{2d}\), with the
last \(2d-1\) entries independent. Define
\[
 B_l(c)=\sum_{a+b=l} c_a c_b
 \sum_{i=0}^d w_i E_{n-i-a} E_{n+i-b}.
\]
Take the first nonzero polynomial \(B_l\). It occurs by
\(l=2d\) because otherwise all symmetric equations through
that order vanish. Indeed every unordered pair at each order
gives a distinct monomial up to a nonzero scalar. The
[symmetric equations bound](gamma_mixed_moments.md#symmetric-equations)
would give \(2d+1\le2d\).

Make the triangular invertible substitution
\[
 c_a=[z^a]\exp(qz+\sum_{k=2}^{2d}Y_k z^k/k).
\]
The resulting polynomial P from \(B_l\) is still nonzero.
After clearing denominators its log height is \(o(X)\), by
the fixed dimension, weight bound and factorial denominators.
Exclude primes dividing a chosen nonzero integer coefficient
or the clearing denominator. This costs \(o(X)\) in log weight.

At every remaining prime in the band put \(r=M-p\). Splitting
the sums at multiples of p gives, modulo \(p^{l+1}\),
\[
 p^{2n}Y_M\equiv p^l P(S(r)).
\]
Here P has its original rational normalization. In detail,
after rescaling the series variable by p the terms from the
single multiple p give \(e^{-z}/(1-z)\). The residual factor
has coefficients \(p^a c_a\) using the power sums excluding p.
Lower degrees in p vanish identically by the choice of l.
In degree l those power sums reduce to \(S_k(r)\), because
the complete nonzero residue system contributes zero for
\(2\le k\le2d<p-1\). The subtracted A terms do not enter
since \(n-d>2d\).

By the counting lemma each p has \(O_d(X^{1-\delta})\)
exceptional M for some \(\delta>0\) depending only on d.
The sum of their prime log weights over all cutoffs is
\(O_d(X^{2-\delta})\) by the prime number theorem. Outside
\(O_d(X^{1-\delta/2})\) cutoffs the additional exceptional
prime weight is at most \(X^{1-\delta/2}\). The available
weight is \(M/2+o(X)\), proving the assertion.

## Full denominator rate

In fact, under the same hypotheses,
\[
 \frac{\log\operatorname{den}(Y_M)}{2nM}\longrightarrow1
 \quad\text{in density on }[X,2X].
\]
Fix a positive integer h and use \(M/(h+1)<p\le M/h\).
The analogues of \(E_k\) are
\[
 f_k=[z^k]e^{-H_h z}\prod_{a=1}^h(1-z/a)^{-1},
 \qquad H_h=\sum_{a=1}^h 1/a .
\]
This follows by splitting off all h multiples of p. The
remaining power sums modulo p are \(S_k(M-hp)\) since the
h full blocks each vanish. For a given p each r in this
band corresponds to just one M.

The vectors \(v_a=(f_{n+i-a})_{-d\le i\le d}\) for
\(0\le a\le h+2d\) span the entire space. Indeed if
\(Q(z)=\prod_{a=1}^h(1-z/a)\), the combinations
\(\sum_{b=0}^h [z^b]Q\,v_{a+b}\), \(0\le a\le2d\),
have coordinates
\[
 \frac{(-H_h)^{n+i}}{(n+i)!}
 \frac{(n+i)^{\underline a}}{(-H_h)^a}.
\]
The row and column factors are nonzero, and the falling
factorials give a Vandermonde matrix on distinct integers.
If all the formal polynomials through degree \(2h+4d\)
vanished, the symmetric bilinear form obtained by polarizing
\(\sum_{i=0}^d w_i x_{-i}x_i\) would vanish on every pair
of these vectors. This contradicts the nonzero weight vector.

Hence the previous proof applies with \(2h+4d\) in place of
\(2d\) and with the coefficients f. For fixed h the log heights
of the coefficients through \(n+d\) are \(O_{h,d}(n\log n)\)
by the common denominator and boundedness of f. Each fixed
finite collection of bands \(1\le h\le H\) therefore gives
a lower ratio \(1-1/(H+1)-o(1)\) outside \(o(X)\) cutoffs.
For the upper bound the denominator divides
\[
 ((n+d)!)^2(\operatorname{den}(q)\,\mathrm{lcm}(1,\ldots,M))^{2(n+d)}
\]
by the cycle count formula. This proves the density limit by
choosing H large for each fixed tolerance.

## Short intervals and variable weights

Let \(\mathcal I_X\subset[X,2X]\) be **any** interval of N
consecutive integers with \(N\to\infty\). The full denominator
rate in density holds on these intervals as well. The weights
may be integer polynomials \(w_i(M)\) of bounded degree with
log coefficient height \(o(X)\), chosen separately for each X.
The vector is assumed nonzero as a polynomial vector. One may
also use a finite menu of such vectors, with the choice made
at each M, if the menu has bounded size.

For the local counting lemma restrict the zeros to any interval
of length \(1\le L\le p\). The identical induction, replacing p
in the count and gap bounds by L, gives
\[
 O_{K,D}\big(L^{1-\delta_m}(E+1)^{\delta_m}\big).
\]
Use the trivial estimate when \(E+1\ge L\); otherwise the chosen
gap length is strictly below p. Applied to each
\(r=M-hp\) interval of length at most N, this gives
\(O_{h,d}(N^{1-\delta})\) exceptions per prime for fixed
weight degree. The resulting total exceptional log weight is
\(O_{h,d}(X N^{1-\delta})\) plus \(N o(X)\) from excluded
primes, still negligible relative to XN.

For the polynomial weights take the first nonzero formal
pairing over \(\mathbb Q(M)\); the same spanning argument applies
there. The nonzero coefficient after triangular substitution
is a polynomial in M and the partial sums. Exclude primes
dividing one nonzero scalar coefficient or a clearing
denominator, at the same log cost as before. Reduction
substitutes r for M modulo p. The local lemma permits this
explicit polynomial dependence on r. Lower pairings vanish
identically before reduction, so no derivative terms are
introduced by evaluating M at \(hp+r\). A union bound suffices
for the finite menu.

## Changing the order along the interval

Partition the N positions into J consecutive blocks. Allow
different n and polynomial weight vectors on every block,
with the hypotheses above uniform over blocks (in particular
the minimum n tends to infinity). If \(J=o(N)\), the conclusion
still holds. For a fixed finite set of prime bands, sum the
exceptional log weights, using the smallest exponent
\(\delta>0\) among these bands. For block lengths \(L_j\)
the result is at most
\[
 O\left(X\sum_j L_j^{1-\delta}\right)+o(XN)
 \le O\left(XN(J/N)^\delta\right)+o(XN).
\]
The excluded prime sets may differ between blocks since their
cost is multiplied only by the length of their own block.
Dividing by XN proves the claim by Markov's inequality and
the preceding finite-band argument. In particular on the full
dyadic interval one can take any nondecreasing order n(M)
with \(n\log n=o(M)\) tending to infinity and admissible
constant weights depending on n alone. There are at most
\(n(2X)+1=o(X)\) blocks.

## A sharper count after three formal cancellations

Fix h. Suppose the first nonzero formal order is three and the
weights are constant throughout the interval. Write
\[
 C_{ab}=\sum_i w_i(f_{n-i-a}f_{n+i-b}+f_{n-i-b}f_{n+i-a}).
\]
Then \(p^{2n-3}Y_M\) modulo p equals
\[
 C_{03}(q^3+3q S_2+2S_3)/6+C_{12}q(q^2+S_2)/2.
\]
Outside the excluded primes this is affine with a nonzero
linear part \(u S_2+v S_3\), since \(q\ne0\). Two zeros at
distance t imply
\[
 \sum_{a=1}^t (u/(r+a)^2+v/(r+a)^3)=0 .
\]
For \(t<p\) the pole at \(-1\) survives, so after clearing
denominators there are at most \(3t\) possible r. On any
interval of length \(L\le p\), consecutive zero gaps of length
at most \(T=\lfloor L^{1/3}\rfloor\) thus contribute at most
\(3T(T+1)/2\) gaps, with at most \(L/T\) longer ones.
This gives \(O(N^{2/3})\) exceptional positions per prime.
Consequently for any fixed \(\epsilon>0\), at most
\(O_{h,\epsilon}(N^{2/3})\) cutoffs lose an additional power
at primes of total log weight at least \(\epsilon X\) in this
band, for sufficiently large X. This counts positions with
many affected primes and does not bound the loss at a single
exceptional prime.

[Exact check](gamma_cutoff_variation.py) for \(n=32,d=8,q=3/5\),
the symmetric two-band weights, and \(257\le M\le321\).
Of 2318 pairs \((M,p)\) with \(M/3<p\le M\), the reduced
denominator exponent was 61 in 2303 cases and 60 in 15 cases.
All residues agreed with the formula above. These finite data
do not establish an asymptotic bound on the maximum loss.

## Real cancellation at a single order

Here q is the actual Euler constant, with no rationality
assumption. Write \(T_j=[z^j]\Gamma(1-z)\),
\(\Delta_j=D_{1,j}/e\), and
\[
 U_j(M)=T_{j,M}(\gamma)-
 \sum_{a=1}^j\frac{(-1)^{a-1}}{a!a^j}.
\]
Extend the cutoff to real \(M\ge1\) by replacing each power sum
by \(\zeta(k)-\sum_{a\ge1}(M+a)^{-k}\). For all sufficiently
large odd j, \(U_j(M)<0\) everywhere. For all sufficiently
large even j it has exactly one real zero \(x_j\), with
\[
 x_j=\frac{T_{j-2}}{2\Delta_j}-\frac5{12}+o(1).
\]
In particular, at most one integer M can have
\(|U_j(M)|<\Delta_j^2/2\) at each such even order.

Indeed the error in the alternating sum is \(o(\Delta_j^2)\).
Integrating over a fixed unit interval where \(\log(1+t)>1\)
gives \(\Delta_j\gg 1/j!\), and the first omitted term times
\((j!)^2\) tends to zero. Splitting the gamma integral at 1
therefore gives
\[
 U_j(M)=(-1)^j\Delta_j+o(\Delta_j^2)-(T_j-T_{j,M}).
\]
The truncated coefficients increase strictly with M for
\(j\ge2\). The loss at 1 is bounded below uniformly for
\(j\ge4\) by the quadratic term as in the mixed moment note.
Also \(\Delta_j\to0\) by dominated convergence, using
\((1+t)e^{-t}\) as majorant. This proves the sign and uniqueness
claims.

Put \(E=\sum_{k\ge2}\sum_{a\ge1}(M+a)^{-k}z^k/k\).
The expansion in the sum of absolute coefficients norm is
\[
 1-e^{-E}=\frac{z^2}{2M}+
 \frac{-z^2/4+z^3/6-z^4/8}{M^2}+O(M^{-3}).
\]
This follows by the trapezoid rule for the quadratic and cubic
tails and a geometric bound for the remaining orders. Since
\(T_j\to1\) by removing the pole at 1, convolution gives
uniformly in j
\[
 T_j-T_{j,M}=a_j/M+b_j/M^2+O(M^{-3}),\qquad
 a_j=T_{j-2}/2,\quad b_j=-T_{j-2}/4+T_{j-3}/6-T_{j-4}/8.
\]
For fixed M the loss stays bounded below by the omitted
quadratic term times \(1/3\), so \(x_j\to\infty\).
Substitution first gives \(x_j\sim a_j/\Delta_j\), then
\(x_j=a_j/\Delta_j+b_j/a_j+o(1)\), as asserted.
For fixed bounded s the same expansion gives
\(U_j(x_j+s)=(2s+o(1))\Delta_j^2\) uniformly. Monotonicity at
\(s=\pm1/3\) restricts every candidate to an interval of
length \(2/3\). Any sequence with \(U_j(M)=o(\Delta_j^2)\)
must satisfy \(M-x_j=o(1)\). No estimate here controls the
distance of these real zeros to the integers at finer scales.

The [interval check](gamma_real_cutoff.py) verifies for every
even j from 6 through 60 that at the displayed approximate
center plus and minus \(1/3\) the scaled values lie above
\(1/2\) and below \(-1/2\), respectively. At the nearest
integer to the center their absolute value exceeds \(10^{-5}\).
Monotonicity thus certifies \(|U_j(M)|>10^{-5}\Delta_j^2\)
for **all** positive integer M for each of these 28 orders.
The left endpoint test fails at j equal to 4.

### How close would suffice?

Write \(L_m=\mathrm{lcm}(1,\ldots,m)\). A sufficient condition
for irrationality would be infinitely many even j with an
integer \(M\) satisfying
\[
 0<|M-x_j|<\frac{1}{3\Delta_j^2\, j!L_M^j}.
\]
Here M must additionally lie within \(1/3\) of \(x_j\).
Indeed differentiation of the tail exponent gives
\(-\partial_M E=\sum_{k\ge2}z^k\sum_{a\ge1}(M+a)^{-k-1}\).
Its leading term is \(z^2/(2M^2)\) with remainder of absolute
coefficient sum \(O(M^{-3})\). Multiplication by the truncated
series yields \(U_j'(M)=(2+o(1))\Delta_j^2\) uniformly within
one unit of the zero. If \(\gamma=a/b\), then eventually
\(b\le j\) and \(M\ge j\). Thus \(b\mid L_M\) and
\(j!L_M^j U_j(M)\) is an integer by the cycle count formula
and the explicit finite sum. In a cycle of length one the
factor \(L_M\gamma\) is integral, and for each length
\(k\ge2\) the factor \(L_M^k H_M^{(k)}\) is integral.
The derivative bound and the
strict inequalities would give a nonzero integer of absolute
value below one. The required distance is
\(\exp(-(1+o(1))jM)\) by the prime number theorem.
The zero location up to \(o(1)\) does not imply this condition.

In fact the strict lower inequality can be dropped. If
\(\gamma=a/b\), the [single-order denominator estimate](gamma_mixed_moments.md#cost-of-direct-rational-truncation)
ensures \(U_j(M)\ne0\) for all sufficiently large even j and
all integer M within \(1/3\) of the zero. Its growth hypothesis
holds since \(\Delta_j=O(2^{-j})\) by integrating
\(\log^j(1+t)/j!\le 2^{-j}(1+t)^2\). More directly, for a
prime \(M/2<p\le M\) we have
\[
 p^j U_j(M)\equiv\sum_{k=0}^j(-1)^k/k!\pmod p.
\]
The nonzero numerator on the right has log size at most
\(\log(j!)=o(M)\), while these primes have total log weight
\(\sim M/2\). Some such prime must therefore certify nonvanishing.
This argument also shows why the integer criterion requires
both an archimedean bound and a local calculation.
