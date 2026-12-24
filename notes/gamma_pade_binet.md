# A dyadic valuation for a Binet Pade correction

Write \(d\mu(t)=dt/(e^{2\pi\sqrt t}-1)\) on the positive real axis.
Its moments are \(\mu_j=|B_{2j+2}|/(2j+2)\) by expanding the
geometric series and integrating. Binet gives at positive integers
\[
 \gamma+\log N=H_N-1/(2N)+\int d\mu(t)/(t+N^2).
\]
For \(r=2^m-1,\ m\ge1\), let \(Q(t)=1+\sum_{j=1}^r q_jt^j\)
be orthogonal to degrees below r. Put \(z=-N^2\) and
\[
 F_m(N)=-\frac{1}{Q(z)}\sum_{j=1}^r q_j
 \sum_{i=0}^{j-1}\mu_{j-1-i}z^i .
\]

**For every even N the reduced denominator of F has 2-part
exactly \(2^m\).** Indeed \(v_2(\mu_j)=-2-v_2(j+1)\)
by the Bernoulli parity lemma in gamma_dyadic_binet.md.
Scale the equations \(\sum_{j=1}^r q_j\mu_{i+j}=-\mu_i\),
\(0\le i<r\), by \(2^{m+2}\). The matrix reduces modulo 2 to
the reversed identity, since \(i+j+1=2^m\) precisely there.
The right side is even and after division by 2 has just one
odd entry at \(i=2^{m-1}-1\). Thus all q are 2-adically even
and only \(q_{2^{m-1}}\) has valuation one. Consequently Q(z)
is a unit, and in the numerator the unique term of valuation
\(-m\) is \(q_{2^{m-1}}\mu_{2^{m-1}-1}\): the other moments
cost at most m+1 powers of two and positive powers of z gain two.

By polynomial division and orthogonality the integral minus F is
\[
 E(N)=\int\frac{Q(t)^2}{Q(-N^2)^2(t+N^2)}\,d\mu(t)>0.
\]
Indeed subtract the two expressions using the polynomial
\((Q(t)-Q(z))/(t-z)\) of degree r-1. All r zeros of Q are
positive: otherwise the polynomial formed from its sign changes
on the positive axis contradicts orthogonality. Hence E decreases
strictly with N. The monic normalization minimizes squared norm
among monic degree r polynomials by orthogonality. Comparing to
\(t^r\) and bounding the monic value at z below in modulus by
\(N^{2r}\) gives \(E(N)\le\mu_{2r}/N^{4r+2}\).

Set \(U(N)=H_N-1/(2N)+F_m(N)\) and \(N=2^k\). Then
\[
 0<\gamma-[(k+1)U(N)-kU(2N)]<(k+1)\mu_{2r}/N^{4r+2}.
\]
For odd k and \(m\le k+1\) the reduced denominator has 2-part
exactly \(2^{k+2}\): the paired half term is \(-(k+2)/(4N)\),
and all other denominators cost at most k+1 powers of two.
At m=5, k=9 the full denominator has 17673 binary digits
while the negative base-two logarithm of the error lies between
808 and 809. Controlling the 2-part alone does not suffice.

## Odd primes at subcritical degree

Write Y for the paired approximation, q for its reduced denominator,
and D for the reduced denominator of the paired correction alone.
Put \(P=\prod_{N<p\le2N}p\). At each such prime the uncorrected
part has the single pole \(-k/p\), since \(k<p\). Therefore
\[
 P/\gcd(P,D)\mid q .
\]
In the 15 checks, four had a nontrivial gcd but none lost any
prime of P. Sharing a prime is necessary but not sufficient:
the correction must have valuation -1 and its product with p
must reduce to k modulo p.

For \(r^2\log(2r)=o(N)\), one has
\[
 \log D=O(r^2\log(2r)+r\log N)=o(N).
\]
Indeed the Bernoulli recursion shows inductively that the
denominator of \(B_j\) divides \((j+1)!\). Hence multiplying all
moments needed for the system and the numerator by
\(((4r+2)!)^2\) makes them integers of log size \(O(r\log(2r))\),
using the moment integral or the even zeta formula.
Cramer's rule supplies integer coefficients for a scalar multiple
of Q, bounded in log size by \(O(r^2\log(2r))\) by determinant
expansion. For each evaluation its denominator divides the common
moment multiplier times the absolute value of this integer
polynomial at the evaluation point. Taking the product for the
two evaluations proves the bound. Thus \(\log q\ge N-o(N)\)
by the prime number theorem.

The error cannot offset this growth. Set \(W(t)=Q(t)/Q(-N^2)\).
On [0,1] the measure density is at least \(1/(e^{2\pi}-1)\).
Expand W in the orthonormal shifted Legendre basis and evaluate
at \(-N^2\). By Cauchy-Schwarz,
\[
 1\le \int_0^1 W(t)^2dt\,
 \sum_{j=0}^r(2j+1)P_j(-2N^2-1)^2
 \le \int_0^1 W(t)^2dt\,(r+1)^2[4(N^2+1)]^{2r}.
\]
The last bound follows by expanding the shifted polynomial as
\(\sum_{i=0}^j\binom ji^2 t^i(t-1)^{j-i}\).
Consequently
\[
 \gamma-Y\ge E(N)\ge
 \frac{[4(N^2+1)]^{-2r}}{(e^{2\pi}-1)(N^2+1)(r+1)^2}.
\]
So \(\log(q|\gamma-Y|)\ge N-o(N)\) whenever
\(r^2\log(2r)=o(N)\). This argument leaves larger degrees open.

## Necessary denominator matching throughout r=o(N)

Rescale the Legendre argument to \(t=r^2u,\ 0\le u\le1\).
The density is bounded below by \(e^{-2\pi r}\) there, giving
\[
 \gamma-Y\ge
 \frac{r^2e^{-2\pi r}[4(1+N^2/r^2)]^{-2r}}
 {(N^2+r^2)(r+1)^2}.
\]
For every \(r=o(N)\) its log is \(-o(N)\), since
\(r\log(N/r)=o(N)\). Thus even bounded \(q|\gamma-Y|\)
on such a subsequence requires \(\log q=o(N)\).

Let B be the reduced denominator before adding the paired correction.
Then \(\log B=2N+o(N)\). The upper bound follows from
\(B\mid 2\operatorname{lcm}(1,\ldots,2N)\). For the lower bound
fix any \(0<\delta<1\) and consider \(\delta N<p\le2N\).
After multiplication by p, the uncorrected expression reduces to
\[
 H_a-k(H_b-H_a),\qquad
 a=\lfloor N/p\rfloor,\quad b=\lfloor2N/p\rfloor .
\]
Here \(H_0=0\). Only finitely many pairs occur for fixed delta,
and \(b>a\). Each numerator is eventually nonzero of size
\(O_\delta(k+1)<p\). Thus all such primes survive for large k.
Apply the prime number theorem, then let delta decrease to zero.

Write \(G=\gcd(B,D)\). At primes where denominator exponents
differ, the larger exponent survives in q. In particular
\[
 BD/G^2\mid q.
\]
Thus for bounded product in the sublinear regime one needs
\(\log(B/G)+\log(D/G)=o(N)\), so both \(\log D\) and
\(\log G\) must equal \(2N+o(N)\). Furthermore for any fixed
delta, all but \(o(N/\log N)\) primes in the indicated interval
must cancel in q, requiring opposite residues after multiplying
both summands by p. For the earlier subcritical regime this
sharpens the lower bound to \(\log(q|\gamma-Y|)\ge2N-o(N)\).

## Overlap forced by two adjacent scales

Use the same degree at N, 2N and 4N. Write \(D_i\) for the
reduced denominator of \(F_m(2^iN)\) for i=0,1,2, and q and q'
for the two paired denominators. Put
\[
 G_*=\operatorname{lcm}_{0\le i<j\le2}\gcd(D_i,D_j).
\]
For \(k\ge5\), the band product P divides \(qq'G_*\).
Indeed if a band prime p avoids both q and q', the two pair
equations imply that the three numbers
\(U(2^iN)/(k+i)\) are equal modulo the p-integral rationals.
If two corrections are p-integral, their uncorrected counterparts
must also agree in this quotient. But after multiplication by p
the three uncorrected residues are
\[
 0,\qquad 1/(k+1),\qquad H_b/(k+2),\quad b=\lfloor4N/p\rfloor=2,3.
\]
They are distinct: the last two differ up to a unit by k-1
or 5k-1, both strictly between zero and p. Thus at least two
correction denominators contain p.

Consequently for \(r=o(N)\), bounded error-denominator products
at both scales require \(\log\gcd(P,G_*)=N+o(N)\). If instead
this log is \(o(N)\), at least one product is at least
\(\exp(N/2-o(N))\). This does not exclude isolated good scales
or different degrees used at the shared point.

## A forced odd-prime residue

Take a prime \(p\ge7\), \(d=(p-1)/2\), \(s=(-1)^d\), and
\(d\le r<2d\). Rescale Q to p-integral coefficients with at
least one unit. Then modulo p
\[
 Q(t)=A(t)(1-2t^d/s),\qquad \deg A\le r-d,\quad A\ne0 .
\]
Indeed \(p\mu_{j-1}\) for \(1\le j<3d\) vanishes modulo p
except at \(j=d,2d\), where it equals \(-s,-1/2\).
This follows from \(pB_{2j}\equiv-1\) when \(p-1\mid 2j\)
and zero otherwise (power sums), with the case \(j=p\)
handled by p-integrality of \(B_{2p}/(2p)\) as in the dyadic
Binet note. Multiply the first d orthogonality equations by p.
For row \(i=d-1-b\), \(0\le b<d\), this gives
\(-s q_b-q_{b+d}/2=0\), taking missing coefficients as zero.
Here \(q_0\) also uses the rescaled normalization.

For \(z=-x^2,\ p\nmid x\), one has \(z^d=s\). If \(A(z)\ne0\),
then \(Q(z)=-A(z)\) modulo p. In the formula for F only
the moment at index d-1 contributes after multiplication by p,
so
\[
 pF_m(x)\equiv s\sum_{b=0}^{r-d}q_{b+d}z^b/Q(z)=2\pmod p .
\]
For \(N<p\le2N\) with both evaluations nonexceptional this
gives \(pY\equiv2-k\pmod p\), hence no cancellation for k>2.
The polynomial has at most r-d roots, but this does not bound
how many varying primes are exceptional at a fixed sample.

## All blocks below the second p-adic pole

Write \(r=Ld+a,\ 0\le a<d,\ L\ge1\), and assume \(2L+1<p\).
With the same primitive normalization,
\[
 Q(t)\equiv A(t)P_L(2t^d/s-1),\qquad
 \deg A\le\min(a,d-1-a),
\]
where \(P_L\) is the ordinary Legendre polynomial. To see this,
write \(Q(t)=\sum_{b<d}t^b C_b(t^d/s)\).
For \(1\le j\le2r\), the scaled moment \(p\mu_{j-1}\) vanishes
modulo p off multiples of d (by the odd-prime denominator argument
in the dyadic note), and at \(j=hd\) it is \(-s^h/h\).
The rows \(i=d-1-b+ud\) therefore give
\(\int_0^1 y^u C_b(y)\,dy=0\bmod p\), meaning coefficientwise
integration with denominators prime to p. There are L such rows,
plus one if \(b\ge d-a\). The degree is at most L, strictly
less if \(b>a\). The monomial moment matrices through degree L
are nonsingular by the Cauchy determinant for \(1/(i+j+1)\);
all factors are units. Hence the only surviving blocks are
multiples of the shifted Legendre polynomial as claimed.

At \(z=-x^2\) with x a unit and \(A(z)\ne0\), write
\(P_L(2y-1)=\sum c_jy^j\). Then
\[
 pF_m(x)\equiv\sum_j c_j H_j
 =\int_0^1\frac{1-P_L(2y-1)}{1-y}\,dy=2H_L\pmod p.
\]
Indeed a monomial in block b of degree \(b+jd\) contributes
the scaled moments at \(d,2d,\ldots,jd\) in the numerator;
since \(z^d=s\) the phases cancel, leaving its value at z
times \(H_j\). The denominator is \(A(z)\) since \(P_L(1)=1\).
For the integral, the difference at consecutive degrees is
\(2/L\) by integrating
\((P_L-P_{L-1})/(x-1)=(P'_L+P'_{L-1})/L\) from -1 to 1.
All denominators are units. Thus for a band prime with both
samples nonexceptional the paired residue is \(2H_L-k\).
If \(a=0\) or \(a=d-1\) there are no exceptional units at all.

## One more digit at exceptional units

Write \(D(x)=Q(-x^2)\) with the primitive scaling above and
\(B(x)=pF_m(x)D(x)\), a p-integral polynomial. Put \(c=2H_L\).
Modulo p both D and B have the factor \(A(-x^2)\): indeed
at the polynomial level, with \(z=-x^2,\ y=z^d/s\), B reduces to
\[
 A(z)\sum_{j=1}^L c_j\sum_{h=1}^j y^{j-h}/h .
\]
The second factor at a unit is c, while the corresponding factor
of D is 1. Hence at an exceptional unit u both \(B-cD\) and
its derivative vanish modulo p.

Set \(\alpha=D(u)/p,\ \beta=D'(u),\
\delta=(B(u)-cD(u))/p\), reduced modulo p. Taylor expansion
modulo \(p^2\) gives
\[
 pF_m(u+pt)\equiv c+\delta/(\alpha+\beta t)\pmod p
\]
when the denominator on the right is nonzero. If \(\delta\ne0\)
and that denominator vanishes, the scaled correction has a pole.
For nonzero beta and delta each finite residue other than c occurs
exactly once. For zero beta and nonzero alpha the residue is constant.
This does not classify simultaneous vanishing of delta and the
denominator.

The checks at (r,p,u)=(7,7,32), (7,11,64), (31,19,128)
give actual residues 1,0,4 and slopes 5,3,0 respectively. All
37 lifts were tested using u+2pt to keep the arguments even.
These primes do not lie in the previous large-prime band for
the indicated samples; they test the local formula only.

## Actual band cancellations at consecutive degrees

For this test allow all degrees r, not just \(2^m-1\); the
odd-prime block argument uses only orthogonality. The exact
three-term recurrence in gamma_pade_band.py examines degrees
1 through 32, \(N=2^k,\ k\ge3,\ N<p\le\min(2N,2r+1)\)
and \(2L+1<p\). It checks the reduced denominator of the full
paired fraction against the local test. Among 219 triples, 25
have at least one exceptional argument. Eight nonexceptional
cancellations have \(k=3,L=2\), hence \(2H_L=k\).

There is one exceptional cancellation: \(r=N=16,\ p=19\).
Here \(L=1\) but the scaled correction residues at 16 and 32
are 2 and 11. Consequently \(5\cdot2-4\cdot11\equiv4\bmod19\),
cancelling the harmonic residue -4 exactly at the pole level.
This rules out universal survival for unrestricted degrees; it
does not show simultaneous cancellation across an entire band
or along an infinite sequence.

## Bounding ordinary cancellations across the band

Let \(k\ge4,\ N=2^k,\ J=\lfloor2r/N\rfloor\). Consider only
primes \(N<p\le2N\) with \(L=\lfloor2r/(p-1)\rfloor\ge1\),
\(2L+1<p\) and both samples nonexceptional. For fixed L every
ordinary cancellation divides the same integer
\[
 b_L=\operatorname{lcm}(1,\ldots,L)(2H_L-k).
\]
It is nonzero: L=1,2 give 2,3 respectively for twice the
harmonic number. For \(L\ge4\) the unique multiple of
the largest power of two gives \(v_2(2H_L)<0\), and
\(2H_3=11/3\).

Since \(L\le J\), the log of the product of all ordinary
cancelling primes is bounded by
\[
 \sum_{L=1}^J\log |b_L|=O(J^2+J\log(k+1)),
\]
using the exponential bound on the least common multiple and
\(H_L\le1+\log L\). Thus for \(r=o(N^{3/2})\) these primes
have total log weight \(o(N)\), or count \(o(N/\log N)\).
For \(r\ge N\) in this range all band primes have a valid block
index eventually. Also for any fixed positive epsilon and
\(J\le(1-\epsilon)\log N\) there are no ordinary cancellations
eventually: the prime number theorem bounds every \(|b_L|\)
by \(\exp(J+o(J)+O(\log(k+1)))<N\) for growing J, and bounded
J is immediate. These estimates impose no restriction on the
number of exceptional roots and do not compare the error with
the denominator at linear or higher degrees.

## Paired exceptional lifts

Fix k and the target pole \(k/p\), and write \(x=N+pt\).
We test whether \((k+1)F_m(x)-kF_m(2x)-k/p\) is p-integral.
Only at t=0 does this directly test the original dyadic sample;
the harmonic target is not recomputed for other lifts.

For each exceptional multiplier \(i=1,2\), put
\(U_i(t)=D(iN)/p+iD'(iN)t\) and
\(e_i=(B(iN)-cD(iN))/p\) modulo p, using the notation of
the one-digit calculation with \(c=2H_L\). For a nonexceptional
multiplier use \(U_i=1,e_i=0\). Necessarily
\[
 (c-k)U_1U_2+(k+1)e_1U_2-ke_2U_1=0\pmod p .
\]
Indeed at exceptional samples divide numerator and denominator
of the scaled correction by p before clearing the denominators.
The reductions are \(cU_i+e_i\) and \(U_i\); at ordinary samples
normalize by the unit denominator. This proves necessity even at
singular lifts, and sufficiency whenever both U values are units.

If \(c\ne k\bmod p\) and all exceptional roots are simple, the
polynomial has degree exactly the number of exceptional multipliers.
Thus at most two lifts can work, or one for a single exceptional
multiplier. Repeated roots require separate checks. Exhausting t
modulo p on the 25 exceptional triples in the degree-32 scan gave
22 triples with one working representative and three with none.
This does not bound the number of primes for which t=0 works.

## Consecutive degrees at the original sample

Use monic orthogonal polynomials \(Q_j\) and set
\(S_j(z)=\int (Q_j(t)-Q_j(z))/(t-z)\,d\mu(t)\).
The correction of degree j is \(-S_j(-x^2)/Q_j(-x^2)\).
Writing \(h_j=\int Q_j^2\,d\mu\), one has
\[
 S_rQ_{r-1}-S_{r-1}Q_r=h_{r-1}.
\]
The initial determinant is \(h_0\); the three-term recurrence
multiplies it by \(h_{r-1}/h_{r-2}\) at each subsequent step,
since the extra integral of \(Q_{r-1}\) then vanishes.

Let A and B be the evaluations of \(Q_r Q_{r-1}\) at
\(-N^2,-4N^2\), respectively. The paired approximants satisfy
\[
 Y_{r-1}-Y_r=h_{r-1}((k+1)/A-k/B).
\]
Put \(u=v_p(A),v=v_p(B),w=v_p(h_{r-1})\). For a band prime
with \(\max(u,v)>w\), simultaneous cancellation requires
\(u=v\) and \(v_p((k+1)B-kA)\ge u+v-w\). Indeed k and k+1
are units, and the difference must be p-integral. Integrality
of the difference alone does not guarantee either cancellation.

Of the 219 scanned triples, 79 have nonintegral difference.
Only three show simultaneous cancellation: degrees (10,11)
and (13,14) at p=11, and (14,15) at p=13, all at N=8.
An isolated successful degree need not satisfy this condition.

## A rational certificate for an isolated degree

Let \(j=r-1,\ a_j=\int tQ_j^2\,d\mu/h_j\), and write
\(\Delta=Y_{j+1}-Y_j\). The determinant formula gives
\[
 0<\Delta<\gamma-Y_j<
 U=\frac{(k+1)h_j}{N^2Q_j(-N^2)^2},\qquad
 U/\Delta\le(k+1)(1+a_j/N^2).
\]
Indeed A and B in the formula above are negative with
\(|B|>|A|\) since the roots are positive. Hence
\(\Delta\ge h_j/|A|\), and \(Y_{j+1}<\gamma\) by the positive
integral remainder. Bounding its degree-j counterpart by replacing
\(t+N^2\) with \(N^2\) gives U. Finally the monic recurrence gives
\[
 |Q_{j+1}(-N^2)/Q_j(-N^2)|
 =N^2+a_j-(h_j/h_{j-1})|Q_{j-1}(-N^2)/Q_j(-N^2)|
 \le N^2+a_j
\]
for positive j. This proves the ratio bound.

In gamma_pade_band.py the 72 pairs \(2\le r\le32,\ k\ge3,\
2^k\le2r+1\) have minimum \(\lfloor q_j\Delta\rfloor\)
equal to 1569451033529971065033 at j=3, N=8, where \(q_j\)
is the reduced denominator of \(Y_j\). This tests each individual
degree without assuming simultaneous success at its neighbor.

## Uniform control of the certificate

Pass to the symmetric measure \(w(u)du=|u|du/(e^{2\pi|u|}-1)\)
on the whole real line. Its pushforward under squaring is exactly
the original measure. Let \(p_n\) be the orthonormal polynomials
with positive leading terms, and \(M_n=\int |u|p_n^2 w\,du\).
Integrating the derivative of \(u p_n^2 w\) on both half-lines
and using \(\int u p_n'p_n w\,du=n\) gives
\[
 \int \frac{2\pi|u|}{1-e^{-2\pi|u|}}p_n^2 w\,du=2n+2,
 \qquad M_n\le(n+1)/\pi .
\]
There are no boundary terms at zero because w is bounded there.
In \(up_n=b_{n+1}p_{n+1}+b_np_{n-1}\), Cauchy-Schwarz with
weight \(|u|w\) gives \(b_n^2\le M_n M_{n-1}\) for positive n.
Since \(p_{2j}(u)=Q_j(u^2)/\sqrt{h_j}\), this proves
\[
 a_j=b_{2j}^2+b_{2j+1}^2\le 2(2j+1)^2/\pi^2.
\]

Let \(\delta(x)=h_j/|Q_{j+1}(-x^2)Q_j(-x^2)|\).
Each positive-degree Q has a zero at most \(a_0=1/10\):
otherwise dividing Q by its smallest linear factor gives a
polynomial whose squared-weight mean of t equals that root
by orthogonality; equivalently the smallest zero is the least
Rayleigh quotient of multiplication by t compressed to lower
degrees. Indeed the quotients by each linear factor form an
eigenbasis of that compression. Testing on constants proves the
bound. Thus one factor of the product grows by at least
\((4N^2+1/10)/(N^2+1/10)>3\) on doubling N and none decrease.
It follows that \(\Delta\ge 2(k+1)\delta(N)/3\).

The single-scale recurrence estimate gives
\(E_{j+1}(N)=E_j(N)-\delta(N)\le a_j\delta(N)/N^2\).
Thus
\[
 1<\frac{\gamma-Y_j}{\Delta}
 \le 1+\frac{3a_j}{2N^2}
 \le 1+\frac{3(2j+1)^2}{\pi^2 N^2}.
\]
In particular the entirely rational difference is asymptotically
exact for sublinear degrees. For \(j=O(N)\), vanishing of
\(q_j\Delta\) along a sequence is equivalent to vanishing of
\(q_j(\gamma-Y_j)\) there.

An even tighter estimate follows directly at degree j+1. All
successive ratios \(|Q_{j+1}(-N^2)/Q_j(-N^2)|\) are at least
\(N^2\): the absolute monic values are determinants of \(N^2I\)
plus the positive compressed multiplication matrices, and the
last diagonal entry of the inverse is at most \(1/N^2\).
Therefore
\[
 E_{j+1}(N)/\delta(N)
 \le \frac{h_{j+1}}{h_j N^4}
 =\frac{b_{2j+1}^2 b_{2j+2}^2}{N^4}.
\]
The equality follows by applying the symmetric recurrence twice.
In particular
\[
 0<\frac{\gamma-Y_j}{\Delta}-1
 \le\frac{3(2j+1)(2j+2)^2(2j+3)}{2\pi^4 N^4}.
\]

## The denominator budget for sublinear degree

For \(1\le j\le N\) put \(T=4j\log(N/j)+2\log N\).
Uniformly in this range,
\[
 -\log(\gamma-Y_j)=T-\log(k+1)+O(j).
\]
Indeed \(\log h_j=4j\log j+O(j)\). For the upper bound use
the monic competitor \(t^j\), giving \(h_j\le\mu_{2j}\), and
Stirling's formula. For the lower bound restrict to \([0,j^2]\)
where the density exceeds \(e^{-2\pi j}\). Rescaling the monic
shifted Legendre minimum for Lebesgue measure gives
\[
 h_j\ge \frac{e^{-2\pi j}j^{4j+2}}
 {(2j+1)\binom{2j}{j}^2}.
\]
The previous recurrence bounds place each absolute ratio
\(|Q_{i+1}(-N^2)/Q_i(-N^2)|\) between \(N^2\) and \(N^2+a_i\).
Thus through degree j+1 the log of the cumulative correction to
the leading monomial is at most \(\sum_{i=0}^j a_i/N^2=O(j)\).
Substitute into \(\delta(N)\), then use
\(2(k+1)\delta(N)/3\le\Delta\le(k+1)\delta(N)\)
and the uniform ratio bound above.

For \(j=o(N)\) this gives
\(\log(q_j(\gamma-Y_j))=\log q_j-T+o(T)\).
Hence a sequence with \(\limsup\log q_j/T<1\) would prove
irrationality; one with \(\liminf\log q_j/T>1\) cannot work.
In particular the unmatched factor \(BD/G^2\) alone must have
log at most \(T+o(T)\) for a bounded product. This is stronger
than merely requiring its log to be sublinear in N. The estimate
does not settle the boundary case or supply a successful sequence.

## A comparison measure with an explicit norm

On the real u axis use \(d\nu=u\,du/\sinh(2\pi u)\). The original
symmetric weight divided by this one is
\((1+e^{-2\pi|u|})/2\), between 1/2 and 1. The transform is
\[
 \int e^{bu}d\nu=\tfrac18\sec^2(b/4),\quad |b|<2\pi .
\]
Indeed expansion on the positive half-line and reflection give
twice the sum of inverse squared distances from b to
\(2\pi+4\pi\mathbb Z\), the partial fraction expansion of secant
squared with the stated scaling. Therefore if
\[
 G(z,u)=\exp(4u\arctan z)/(1+z^2),
\quad \int G(z,u)G(w,u)d\nu=\frac{1}{8(1-zw)^2},
\]
where the second equality follows by the cosine addition formula
near zero (exponential domination permits coefficient extraction).
The degree n coefficient has leading term \(4^nu^n/n!\).
The monic polynomials thus have squared norms
\(n!(n+1)!/(8\cdot16^n)\). Write \(R_j(u^2)\) for the monic
degree 2j member, and \(H_j^*= (2j)!(2j+1)!/(8\cdot16^{2j})\).
Comparison at the two monic minima gives
\(H_j^*/2\le h_j\le H_j^*\).

For either measure, the single-scale error equals the minimum
of \(\int W(u^2)^2/(u^2+N^2)\) against that measure, over
polynomials of degree at most j with \(W(-N^2)=1\). Indeed any
perturbation of the normalized orthogonal polynomial has factor
\(u^2+N^2\), so the cross term integrates to zero. In particular
the original error is between half and all of the comparison error.

Put \(C=[z^{2j}](1+z)^{2N-1}/(1-z)^{2N+1}\). Substitution
in \(G(-iz,iN)\) gives \(|R_j(-N^2)|=(2j)!C/4^{2j}\).
The comparison mean of \(u^2\) against the squared normalized
polynomial is \(a^*=(2j+1)^2/8\): the two neighboring squared
recurrence coefficients are \(n(n+1)/16\) at n=2j and 2j+1,
by the displayed norms and symmetry. Jensen's inequality and
the trivial upper bound for the reciprocal give
\[
 \frac{2j+1}{16C^2(N^2+a^*)}\le E_j(N)
 \le\frac{2j+1}{8C^2N^2}.
\]
For j positive the smallest-root estimate above gives
\(E_j(2N)\le E_j(N)/9\) by comparison of integral formulas.
Therefore with \(W=(k+1)(2j+1)/(8C^2N^2)\),
\[
 \frac{4W}{9(1+a^*/N^2)}\le\gamma-Y_j\le W.
\]
For j=O(N) this determines the negative log error up to O(1),
including at linear degrees, using only a positive integer
coefficient. The denominator q is still needed independently.

## Using the comparison polynomial in the original integral

Write \(I(N)=\int d\mu(t)/(t+N^2)\). Switching to the comparison
measure outright would give \(2(I(N)-I(2N))\) by dilation, so
the gamma term cancels. Instead use the rational correction
\[
 F^*(N)=\frac1{R_j(-N^2)^2}\int
 \frac{R_j(-N^2)^2-R_j(t)^2}{t+N^2}\,d\mu(t).
\]
The quotient inside the integral is a polynomial of degree
2j-1 with rational coefficients. Its evaluation uses the original
Bernoulli moments. The remaining error is exactly the original
quadratic functional at the comparison minimizer. It lies between
the original minimum and the comparison minimum, hence within
a factor two of the original single-scale optimum.

Pairing these corrections in place of F gives the same displayed
bounds in terms of W: the comparison polynomial also has a root
at most its degree-zero mean \(1/8\), so doubling N reduces
the trial error by at least a factor nine. At j=31, N=512 the
reduced denominator now has 3576 bits rather than 17673, with
both negative base-two log errors between 808 and 809. The
denominator times the error still exceeds \(2^{2766}\).

## One normalization for both samples

At the second sample replace \(R_j(t)\) by \(R_j(t/4)\).
Both normalizing values are now \(R_j(-N^2)\). After setting
\(t=4v\) in the second integral, the paired measure is
\[
 d\lambda(v)=\left(\frac{k+1}{e^{2\pi\sqrt v}-1}
 -\frac{k}{e^{4\pi\sqrt v}-1}\right)dv
 =d\mu(v)+\tfrac{k}{2}\,d\nu_*(v),
\]
where \(\nu_*\) is the pushforward of the comparison measure
under squaring. Thus its moment of order i is
\((k+1-k/4^{i+1})\mu_i\). Use this measure in the polynomial
quotient for \(F^*(N)\) and add the result to the paired harmonic
and half terms, obtaining Z. Its error is the integral of
\(R_j(v)^2/[R_j(-N^2)^2(v+N^2)]\) against this positive measure.
Since \(\mu\) lies between half and all of \(\nu_*\), putting
\(w=(2j+1)/(8C^2N^2)\) gives
\[
 \frac{(k+1)w}{2(1+a^*/N^2)}
 \le\gamma-Z\le\frac{k+2}{2}w.
\]
At j=31, N=512 the reduced denominator has 2684 bits with
negative log error in base two between 808 and 809. This
improves the tested denominator, but the product still exceeds
\(2^{1874}\).

## A linear-degree exclusion for the shared normalization

Let q be the reduced denominator of Z. For every odd prime
\(p>4j+1\) not dividing C, the polynomial correction is p-integral.
Indeed the monic recurrence has only powers of two in its
denominators, and division by the monic linear factor introduces
none. The moments through index \(2j-1\) involve Bernoulli
indices at most 4j and are p-integral by their recursion.
Finally \(R_j(-N^2)=(-1)^j(2j)!C/4^{2j}\) is a p-unit.

For \(1\le j\le N/16\), all primes \(N/4+1<p\le2N\) except
possibly those dividing C therefore survive in q for large N,
by the harmonic residue calculation above. Consequently
\[
 \log q\ge 7N/4-\log C+o(N).
\]
Positivity of the generating series at \(z=1/32\) gives
\[
 \log C\le 2j\log32+2N\log(33/31)-\log(1-32^{-2})
 \le 0.559N+O(1).
\]
The shared error lower bound now yields uniformly
\[
 \log(q(\gamma-Z))\ge 7N/4-3\log C-O(\log N)+o(N)
 \ge 0.073N+o(N).
\]
Thus no sequence in this degree range can make the product
vanish. For \(j=o(N)\) one can instead take \(z=j/(2N)\),
giving \(\log C=o(N)\), and use every fixed band
\((\delta N,2N]\) to obtain the lower bound \(2N-o(N)\).

## When the normalization itself has a band prime

Let f and g be the two trial corrections at N and 2N with shared
normalization. For \(p>4j+1\) dividing C, put \(e=v_p(C)\).
Then \(C^2 f\) and \(C(f-g)\) are p-integral. The first claim
follows by polynomial division. For the second, the measure
for f-g is half the comparison measure. Writing \(z=-N^2\),
the factorization
\[
 \frac{R_j(z)^2-R_j(t)^2}{t-z}
 =(R_j(z)+R_j(t))\frac{R_j(z)-R_j(t)}{t-z}
\]
shows that the term with \(R_j(t)\) integrates to zero by
orthogonality. The other contains \(R_j(z)\), cancelling one
normalizing factor. The remaining moments are p-integral.

For \(N<p\le2N\), the full expression is therefore
\(f+k(f-g)-k/p\) modulo p-integral rationals. If \(C^2f\)
is a unit, its denominator exponent in the full expression is
exactly 2e, since the other terms cost at most e. Otherwise the
exponent is at most \(2e-1\), with further cancellation undecided.

The scan for \(4\le k\le9,\ 1\le j<\min(75,N/2)\) found 33
triples with a band prime dividing C above the cutoff. Of these
31 had full exponent 2e. At (N,j,p)=(64,14,109),(256,22,293)
one has e=1 and the surviving exponent is one in both cases.

## Separation of candidate degrees

For the shared trial at fixed N, let \(1\le j<l\le N/12\).
For large N, every prime \(N/3+1<p\le2N\) missing from both
reduced denominators must divide both \(R_j(-N^2)\) and
\(R_l(-N^2)\) by the harmonic residue argument. The monic
recurrence is
\[
 R_{i+1}(t)=(t-a_i^*)R_i(t)-b_i^* R_{i-1}(t),\quad
 b_i^*=(2i)^2(2i-1)(2i+1)/256 ,
\]
by squaring the symmetric recurrence. Every relevant positive-index
backward coefficient is a p-unit. Thus neighbors cannot vanish
together by descent to \(R_0=1\).

For a gap \(h=l-j\), reduce the recurrence at such a shared
prime. Starting with \(R_j=0\) modulo p, one gets
\(R_l=K_{h-1}R_{j+1}\) modulo p, where \(K_0=1,K_{-1}=0\) and
\[
 K_s=(-N^2-a_{j+s}^*)K_{s-1}-b_{j+s}^*K_{s-2}.
\]
This is the characteristic determinant at \(-N^2\) of the
principal block on indices j+1 through j+s of the positive
multiplication matrix. Thus it is nonzero. By Hadamard's inequality
for positive definite matrices, \(|K_s|\le(2N^2)^s\), and the
recurrence makes \(16^s K_s\) integral. All jointly missing primes
therefore have product at most \((32N^2)^{h-1}\).

This gives a sparsity bound. At \(j\le N/12\), evaluating the
generating series at \(1/24\) gives
\(\log C\le N(\log(24)/6+2\log(25/23))+O(1)<0.697N\)
eventually. If \(q_j(\gamma-Z_j)\le1\), then
\(\log q_j\le1.394N+O(\log N)\). Consequently missing primes
in the above band have total log weight at least \(0.27N\)
eventually. Eight such degrees within an interval of length
\(N/(1000\log N)\) would have union weight at least
\((8\cdot0.27-28\cdot0.002-o(1))N\) by pairwise subtraction,
exceeding the entire band's \((5/3+o(1))N\). Thus only
\(O(\log N)\) candidate degrees remain up to \(N/12\) per N.
This does not rule out a single candidate per N.

## Constant bound by a short interval lcm

In fact at most seven candidates can occur in any interval of
length \(N/5000\) inside the preceding range for large N. Put
\(F(z)=(1+z)^{2N-1}/(1-z)^{2N+1}=\sum c_i z^i\).
Then \(c_{2j}=C_j\), and differentiation gives
\[
 c_{i+1}=4Nc_i/(i+1)+c_{i-1},\qquad c_0=1,\ c_{-1}=0.
\]
Set \(m=2j,\ M=2(l-j)\). For a jointly missing prime p we
have \(c_m=c_{m+M}=0\bmod p\) but \(c_{m+1}\ne0\bmod p\)
by backward recurrence, since \(m+M<p\). Let \(y_m=0\),
\(y_{m+1}=1\), and continue by the same recurrence. Thus p
divides the numerator of \(y_{m+M}\).

The generating function starting at m+1 is
\[
 F(z)\int_0^z(m+1)t^m
 \left(\frac{1-t}{1+t}\right)^{2N}dt .
\]
Indeed applying \((1-z^2)d/dz-(4N+2z)\) gives \((m+1)z^m\).
Both power series outside the integration operation have integral
coefficients, so \(D=\operatorname{lcm}(m+1,\ldots,m+M)\)
clears the desired coefficient. Moreover
\[
 D\mid {m+M\choose M}\operatorname{lcm}(1,\ldots,M).
\]
For each prime power occurring in the interval, every level
above M contributes one to the binomial valuation by Legendre's
formula; the lower levels are covered by the second factor.

Since the positive recurrence is increasing through the range
in question, \(0<y_{m+M}\le (5N)^M/M!\), by bounding the
step to index m+i by a factor \(5N/i\). Using
\(\operatorname{lcm}(1,\ldots,M)\le4^M\) and \(m+M\le N\)
therefore gives
\[
 \log(Dy_{m+M})\le M\log(20e^2 N^2/M^2).
\]
For \(M\le N/2500\) the right side is increasing in M and
below \(0.009N\). The jointly missing primes divide the positive
integer on the left inside the log. Thus eight candidates in an
interval of length \(N/5000\) would require union log weight
at least \((8\cdot0.27-28\cdot0.009)N>5N/3+o(N)\).
Covering the range by 417 intervals now gives a constant bound
2919 independent of N. This leaves isolated candidates unresolved.

## Exact 2-part for the shared trial

Write \(C_i=[z^{2i}](1+z)^{2N-1}/(1-z)^{2N+1}\).
All are odd by reduction to \(1/(1-z^2)\) modulo two.
Normalize \(R_j(t)\) by multiplying by \(4^{2j}/(2j)!\).
Its coefficient of \(t^h\), for positive h, has valuation at
least \(4h-v_2((2h)!)\ge2h+1\) by expanding G: the arctangent
series has only odd denominators. The square has the same lower
bound. In the divided difference defining f, a degree h term
uses moments through index h-1, costing at most
\(2+\lfloor\log_2 h\rfloor\) powers of two. Since the normalized
evaluation is a unit, f is 2-integral.

As f-g is half the comparison correction, the adjacent determinant
identity for the comparison measure telescopes to
\[
 f-g=\sum_{i=0}^{j-1}\frac{1}{2(i+1)C_i C_{i+1}}.
\]
Indeed each increment equals \(H_i^*/(2|R_i(-N^2)R_{i+1}(-N^2)|)\).
Only the largest power of two up to j gives the lowest valuation.
Hence \(v_2(g)=-1-\lfloor\log_2 j\rfloor\), and for odd k
and \(1\le j\le N\) the shared approximation Z has denominator
2-part exactly \(2^{k+2}\): the paired half term dominates both
the harmonic terms and \(f+k(f-g)\). This is only logarithmic
in N in bit cost, so it cannot add a linear obstruction.

## Exact large-prime pole of the difference

Write \(S_i=f_i-g_i\), with \(S_0=0\). Suppose \(p>4j+1\)
and \(e=v_p(C_j)>0\). Then
\[
 v_p(S_j)=-e,\qquad
 C_j S_j\equiv(2jC_{j-1})^{-1}\pmod{p^e}.
\]
Indeed \(C_{j-1}\) is a unit by backward recurrence for the
monic comparison polynomials, since all factorial factors up to
2j are units. Orthogonality cancels one normalizing factor in
the comparison correction, so \(S_{j-1}\) is p-integral (also
when j=1). The last increment in the sum above proves both claims.

For \(N<p\le2N\), a necessary and sufficient condition for
complete cancellation in Z is consequently
\[
 C_j f_j\equiv k\left(C_j/p-(2jC_{j-1})^{-1}\right)\pmod{p^e},
\]
where congruence means the difference has valuation at least e.
In particular a nonintegral left side prevents cancellation.
For e at least two the multiplier of k is a unit, so at fixed
N the formal coefficient of the paired correction has at most
one admissible residue class modulo \(p^e\). For e=1 it can
vanish and then the left side must vanish as well. The actual
coefficient remains fixed at \(k=\log_2 N\).

## A nonzero resultant independent of the sample

Define the rational polynomial
\[
 B_j(z)=\int\frac{R_j(z)^2-R_j(t)^2}{t-z}\,d\mu(t).
\]
For every root \(\lambda\) of \(R_j\) one has \(B_j(\lambda)>0\).
Indeed the roots are positive and simple, and
\(h(t)=d\mu/d\nu_*=(1+e^{-2\pi\sqrt t})/2\) is strictly decreasing.
Orthogonality against \(R_j(t)/(t-\lambda)\) gives
\[
 B_j(\lambda)=\int R_j(t)^2
 \frac{h(\lambda)-h(t)}{t-\lambda}\,d\nu_*(t)>0.
\]
Thus \(D_j=\operatorname{Res}(R_j,B_j)\) is strictly positive,
being the product of these values since \(R_j\) is monic.

For \(p>4j+1\) both polynomials are p-integral. If \(p^e\Vert C_j\)
and the exponent in the correction f drops below 2e, then
\(-N^2\) is a common root modulo p, so p divides the numerator
of \(D_j\). More precisely \(v_p(D_j)\ge
\min(e,v_p(B_j(-N^2)))\) by the polynomial resultant identity.
Thus outside a finite list depending only on j the entire
exponent 2e survives in Z at band primes. This is not uniform in
growing j: nonvanishing alone does not bound the relevant factors
of the resultant sharply enough.

## One resultant budget over all dyadic samples

For fixed j let \(A_j\) be the positive reduced numerator of
\(D_j\). In the band \(N<p\le2N,\ p>4j+1,\ p\mid C_j(N)\)
write \(e=v_p(C_j(N))\), and let b be the exponent of p in the
reduced denominator of Z. Then
\[
  0\le 2e-b\le 2v_p(A_j).
\]
Indeed if \(v_p(A_j)<e\), the resultant bound forces
\(v_p(B_j(-N^2))\le v_p(A_j)\). The f term then has denominator
exponent strictly above e and cannot be canceled by the remaining
terms. Otherwise the inequality is immediate. The bands for
different dyadic samples are disjoint, so the product of
\(p^{2e-b}\) over all such primes and samples divides \(A_j^2\).

For an explicit bound put \(M=((4j+1)!)^2\),
\(U=16^j(1+4j^2)^j\), \(V=16^{2j}M(1+4j^2)^{2j}(4j)!\).
Then
\[
 A_j\le U^{2j-1}V^j.
\]
Indeed \(16^jR_j\) is integral by the recurrence, and its
coefficient 1-norm is bounded by U: the positive roots sum to
\(\sum_{i<j}a_i^*\), and each is at most \(4j^2\) by the
row-sum bound on the symmetric tridiagonal compression with
diagonal \(a_i^*\) and off-diagonals \(\sqrt{b_i^*}\).
The polynomial \(16^{2j}MB_j\) is integral by the Bernoulli
recursion. Its 1-norm is at most V since each monomial in the
divided difference contributes moments with total magnitude
at most \((4j)!\): use
\(\mu_i=2(2i+1)!\zeta(2i+2)/(2\pi)^{2i+2}\)
for \(0\le i<2j\). Apply Hadamard to the Sylvester matrix of
these two integer polynomials; its nonzero determinant is an
integer multiple of \(A_j\).

Thus if the lost log weight at a sample is at least \(\eta N\)
for fixed \(\eta>0\), the sum of all such N at fixed j is at
most \(2\log(A_j)/\eta=O_\eta(j^2\log(2j))\). This bound does
not exclude losses of order N when j itself is of order N.

## Uniform bound on the number of large-loss scales

Let \(L_j(N)\) denote the log of the lost factor above, summing
only over \(N<p\le2N,\ p>4j+1,\ p\mid C_j(N)\). A nonzero
loss forces \(x=N/j>2\), and \(L_j(N)\le 2\log C_j(N)\).
Evaluate the positive generating series at \(z=1/(2x)<1/4\):
\[
 \log C_j(N)\le 2j\log(2x)+2N\log\frac{1+z}{1-z}
                  -\log(1-z^2)
 \le 2j\log(2x)+3j.
\]
Indeed the log ratio is at most \(2z/(1-z^2)\), and the last
term is at most \(\log(16/15)\). Thus the relative loss is at
most \(f(x)=(4\log(2x)+6)/x\), decreasing for \(x>2\).
The first dyadic N above 2j has \(2<x\le4\). Summing over
successive doublings gives the uniform estimate
\[
 \sum_{N=2^k} L_j(N)/N\le\sum_{s\ge0}f(2^{s+1})
 =6+12\log2.
\]
In particular for fixed positive eta at most
\(\lfloor(6+12\log2)/\eta\rfloor\) scales have loss at least
\(\eta N\), independently of j. Each such N is at most
\(x_\eta j\) for any fixed \(x_\eta>2\) with \(f(x_\eta)<\eta\);
their sum is below \(2x_\eta j\), improving the earlier aggregate
bound to \(O_\eta(j)\). This is a bound on a selected prime band,
not on all denominator cancellation.

## The first band below the moment cutoff

Suppose \(2j+1<p\le4j+1,\ p^2>2N\), and write
\(d=(p-1)/2,\ z=-N^2,\ R_j(t)^2=\sum_{h=0}^{2j}a_ht^h\).
Assume \(R_j(z)\) is a p-unit. Then the shared approximation Z
has at most a simple pole at p and
\[
 pZ\equiv H_{\lfloor N/p\rfloor}
 -k(H_{\lfloor2N/p\rfloor}-H_{\lfloor N/p\rfloor})
 +\frac{(-1)^d}{R_j(z)^2}\sum_{h=d}^{2j}a_hz^{h-d}\pmod p .
\]
Indeed among the moments used in f only the one at index d-1
can have a pole, since \(j<d\le2j<2d\). Its scaled residue
is \(-(-1)^d\) by the Bernoulli denominator formula. The
coefficient of \(t^{d-1}\) in the divided difference for f is
\(-\sum_{h=d}^{2j}a_h z^{h-d}\). In g the same moment is
multiplied by \(4^{-d}\equiv1\), so f-g is integral at p.
The harmonic terms contribute the indicated two finite sums.
Thus vanishing of this residue is equivalent to p-integrality.

For \(1\le j\le32,\ 4\le k\le8\), check_middle_band verified
1157 eligible triples by exact rational arithmetic. In 18 of
these the harmonic residue was nonzero and the total residue
vanished. This is not a count for primes with nonunit evaluation.

## Forced denominator powers below the factorial cutoff

Suppose \(4j/3+1<p\le2j+1,\ p^2>2N\), put \(d=(p-1)/2\),
\(s=(-1)^d,\ z=-N^2\). Then modulo p
\[
 R_j(t)=(t^d-s)A(t),\qquad \deg A=j-d<d/2.
\]
Indeed the monic symmetric polynomial of degree p is u times
the degree p-1 polynomial by the recurrence, since its backward
coefficient is \(p(p-1)/16\). It vanishes at every \(u=ix\)
for integral x modulo p: by the generating function its evaluation
is \(p!i^p/4^p\) times an integer coefficient of
\((1+w)^{2x-1}/(1-w)^{2x+1}\), interpreting i in a quadratic
extension if needed. Thus \(R_d(t)\) has all d distinct roots
\(-x^2\) for nonzero x. The symmetric recurrence propagates
divisibility by \(u^{p-1}-s\) through every later degree.

Write \(R_j^2=\sum a_ht^h\). Of the moments used, only the ones
at indices d-1 and 2d-1 can have poles, with scaled residues
\(-s,-1/2\), respectively. Both are unchanged by dilation since
\(4^d=1\bmod p\). Therefore
\[
 pR_j(z)^2(f+k(f-g))
 \equiv\sum_h a_h z^h H_{\lfloor h/d\rfloor}
 \equiv(-2+3/2)A(z)^2\pmod p .
\]
The last step uses the three disjoint blocks of
\((t^{2d}-2st^d+1)A(t)^2\) and \(z^d=s\). If A(z) is nonzero
modulo p, the denominator exponent of Z is exactly
\(1+2v_p(R_j(z))\ge3\), since the harmonic part costs at most
one power. The scan at j=2 through 32 and k=4 through 8 verified
422 such exponents and found six exceptional triples with A(z)
zero, for which the formula alone does not determine the exponent.

## Multiple blocks and sparse exceptions in degree

Fix a positive integer a. Take \(p^2>2N,\ p>2a+1\) and
\(ap\le2j<(a+1/2)(p-1)\). Write \(b=2j-ap\) and denote the
monic symmetric polynomials by \(P_i(u)\). Their recurrence
\(P_{i+1}=uP_i-i(i+1)P_{i-1}/16\) resets at multiples of p.
Thus \(P_{ap+b}=P_p^aP_b\) modulo p, with
\(P_p=u(u^{p-1}-s)\). In particular
\[
 R_j(t)^2=(t^d-s)^{2a}t^aP_b(\sqrt t)^2\pmod p.
\]
The last factor including \(t^a\) has degree \(a+b<d\).
The moment calculation now has scaled residues \(-s^h/h\)
at indices hd-1 for \(1\le h\le2a\); all other scaled moments
vanish, and dilation does not change them. At \(z=-N^2\)
the block sum gives
\[
 pR_j(z)^2(f+k(f-g))\equiv
 -z^aP_b(iN)^2/(2a)\pmod p,
\]
since \(\sum_h(-1)^h\binom{2a}hH_h=-1/(2a)\) by integrating
the binomial expansion. Here i is a square root of -1.
If \(P_b(iN)\ne0\), the denominator exponent is at least
\(2a+1\), by the factorial in the evaluation of \(R_j\).

At fixed p and N, at most \(O(p^{2/3})\) admissible b are
exceptional. Two zeros at b and b+g have even gap g since b has
fixed parity. The intervening recurrence starts at \(P_{b+1}\ne0\)
by descent. Its multiplier at b+g is a polynomial in b of
degree g-2: for g=2h the leading coefficient is
\(h(iN)(-1/16)^{h-1}\), nonzero. Indeed the recurrence expands
as tilings of g-1 slots by singles of weight iN and adjacent
pairs of leading weight \(-b^2/16\); the top degree uses one
single in any of h positions. Hence gaps up to \(p^{1/3}\)
occur \(O(p^{2/3})\) times by root counting, and larger adjacent
gaps occur at most \(p^{2/3}\) times by total length.

For fixed \(0<c<C\), consider \(cN\le j\le CN\). For each
fixed a the eligible primes satisfy
\(4j/(2a+1)+1<p\le2j/a\); their total log weight is
\(2j/(a(2a+1))+o(N)\) uniformly by the prime number theorem.
The exceptional weight summed over all j is \(O_a(N^{5/3})\)
by the gap bound and \(\sum_{p\le X}\log p=O(X)\).
The bands are disjoint, so for each fixed A, except at
\(O_{A,c,C}(N^{2/3})\) degrees, one has
\(\log q_j\ge 2j\sum_{a=1}^A 1/a-2N\)
by discarding degrees with weighted exceptional loss above N.
On this interval the error has negative log \(O_{c,C}(N)\)
by the shared bound and evaluation of the generating function
at 1/2. Choosing A sufficiently large proves that at most
\(O_{c,C}(N^{2/3})\) degrees have \(q_j(\gamma-Z_j)\le1\).
This leaves a sparse sequence possible.

## Linear separation of successful degrees

For every fixed \(0<c<C\) there is \(\epsilon>0\) such that
distinct successful degrees in \([cN,CN]\) have gap at least
\(\epsilon N\) for large N. Here success means
\(q_j(\gamma-Z_j)\le1\). Suppose otherwise along a sequence
with \(j<l,\ M=2(l-j)=o(N)\). By the error bound both log
denominators are at most KN for some fixed K. Fix A so large
that \(2c\sum_{a=1}^A1/a>2K+1\).

Intersect the eligible bands for j and l separately for each
\(1\le a\le A\). The endpoints move by \(o(N)\), so these
intersections have total log weight, with weights \(2a+1\),
equal to \(2j\sum_{a=1}^A1/a+o(N)\) by the prime number theorem.
At any prime not exceptional at both degrees the weight is paid
by at least one denominator. Consequently the jointly exceptional
primes have unweighted log sum \(\gg N\) since A is fixed.

However the same short-interval transfer as above applies to all
these primes. Set \(m=2j,\ b=m-ap,\ b'=b+M\). In the residue
field write \(v_i=4^i P_i(\mathrm iN)/(\mathrm i^i i!)\),
where \(\mathrm i^2=-1\). Up to index b' the factorials are units
and \(v_{i+1}=4Nv_i/(i+1)+v_{i-1}\). Both \(v_b,v_{b'}\)
vanish but \(v_{b+1}\ne0\). Since \(b\equiv m\bmod p\), this
implies \(y_{m+M}=0\bmod p\) for the same rational transfer
initialized at m,m+1 by 0,1, independently of p and a.

Indeed none of \(m+1,\ldots,m+M\) is divisible by such a p,
since their residues are \(b+1,\ldots,b'\) strictly below p.
Put \(D=\operatorname{lcm}(m+1,\ldots,m+M)\). The generating
function and binomial divisibility above imply
\[
 \log D\le M\log(e(m+M)/M)+M\log4=o(N).
\]
The maximum of two successive absolute values in the transfer
grows by a factor at most \(1+4N/m\le1+2/c\) per step.
Thus \(Dy_{m+M}\) is a positive integer with log \(o(N)\),
yet divisible by every jointly exceptional prime. This contradicts
the lower bound and proves the asserted separation. In particular
only \(O_{c,C}(1)\) degrees can succeed in the interval, a
strengthening of the gap count, not an exclusion of isolated degrees.

## Excluding superlinear degrees

All exceptional primes in the multiple-block argument divide the
same integer \(C_j(N)\). In fact write \(2N=hp+v\) with
\(1\le v<p\), which is possible since N is dyadic. Modulo p
the generating function for C factors as
\[
 (1+z)^{v-1}(1-z)^{p-v-1}
 \frac{(1+z^p)^h}{(1-z^p)^{h+1}}.
\]
The first factor pair has degree p-2. Thus the coefficient at
ap+b is a multiple of the coefficient at b for \(0\le b<p\).
The latter is \(4^bP_b(\mathrm i N)/(\mathrm i^b b!)\), proving
the assertion. In particular use only a=1 and primes
\(4j/3+1<p\le2j\). For \(j\ge32N\) the condition on \(p^2\)
holds; the total log weight is \(2j/3+o(j)\), and at most
\(\log C_j(N)\) can be exceptional. Hence
\[
 \log q_j\ge 2j-3\log C_j(N)+o(j).
\]

Put \(x=j/N\ge32\). Positivity at \(z=1-1/x\) gives
\[
 \log C_j(N)\le 2j/(x-1)+2N\log(2x)+\log x
 \le 0.325j+o(j).
\]
Both ratios decrease for this range and \(\log x\le\log j\).
The shared error bound loses only a polynomial factor besides
\(C_j(N)^{-2}\), uniformly even for fixed N. Therefore
\[
 \log(q_j(\gamma-Z_j))\ge 0.375j+o(j).
\]
Combined with the small-degree exclusion and linear separation,
this leaves at most a constant number of candidates over **all**
positive degrees per sufficiently large N. They must lie strictly
between N/16 and 32N. This does not preclude an infinite sequence
with one candidate per scale.

## Combining the first hundred bands

The same exclusion holds uniformly for \(j\ge12N\). Use the
disjoint bands \(4j/(2a+1)+1<p\le2j/a\), \(1\le a\le100\).
All their primes eventually have \(p>2a+1,\ p^2>2N\), since
the number of bands is fixed. Their combined log weight is
\[
 Sj+o(j),\qquad S=\sum_{a=1}^{100}\frac{2}{a(2a+1)}>1.2174 .
\]
Each nonexceptional prime contributes at least three powers to q,
and the product of all exceptional primes divides C, not one copy
of C per band. Hence
\[
 \log(q_j(\gamma-Z_j))\ge 3Sj-5\log C_j(N)+o(j).
\]
With \(x=j/N\ge12\), the same positive series estimate gives
\(\log C_j(N)/j\le 2/11+\log(24)/6+o(1)<0.7115+o(1)\).
The resulting lower bound exceeds \(0.094j\) eventually.
Thus the residual window can be narrowed to \(N/16<j<12N\).

## Finite window audit

For N=16,32,64,128,256 the open window contains respectively
190,381,763,1527,3055 integer degrees. The integer sieve in
gamma_trial_sieve.py multiplies the shared error lower bound by
a divisor of the reduced denominator. It uses primes above
4j+1 with nonzero harmonic residue and unit C, plus the disjoint
multiple-block bands with unit C and guaranteed powers \(2a+1\).
Both tests require \(p^2>2N\). This leaves 51,84,130,212,349
degrees, respectively. For each remaining degree the script
computes the reduced fraction using \(16^j R_j\) and the moments
of the paired measure. In all 5916 cases the certified product
exceeds one. This calculation uses no floating-point value of
gamma and makes no claim about the asymptotic exclusions at
these particular small N outside the tested window.

## A fixed small prime at high multiplicity

Let \(P=3^a,\ a\ge2,\ 2j=P+1\) and \(z=-N^2\). The exact
3-part of the reduced denominator of the shared trial Z is
\[
 v_3(q_j)=2v_3(R_j(z))+a+1=P+a+2v_3(C_j(N))
\]
provided \(2N<3^{P+a}\). Indeed the recurrence modulo 3 gives
\(P_{P+1}(u)=(u^3+u)^{P/3}u\) for the monic symmetric family.
Squaring it yields
\(R_j(t)^2\equiv t^{P/3+1}(t+1)^{2P/3}\);
the coefficient one below the leading term vanishes modulo 3.
Thus the coefficient of \(t^{P-1}\) in the divided difference
\((R_j(z)^2-R_j(t)^2)/(t-z)\) is \(-z\bmod3\), a unit.

The paired moment at index h-1 has 3-adic valuation
\(-1-v_3(h)\), since the multiplier \(k+1-k/4^h\) is a unit
and \(v_3(B_{2h})=-1\). For \(1\le h\le P+1\) the unique
minimum occurs at h=P. The correction therefore has exactly
the claimed pole, using \(v_3((P+1)!)=(P-1)/2\). The harmonic
terms have strictly smaller denominator exponent by the condition
on N. This is an exact local result only on the indicated degrees.

## Odd prime powers with a short tail

Take any odd prime p, \(P=p^a,\ a\ge2,\ d=(p-1)/2,\ H=dP\),
and \(2j=H+r,\ 0\le r<p\). Put
\[
 D_m=[w^m](1+w)^{2N-1}(1-w)^{-2N-1},\qquad
 E=P+a+2v_p(D_{2j}).
\]
For \(N=2^k,\ 2N<p^{P+a}\), the reduced denominator satisfies
\[
 v_p(q_j)\le E,\qquad v_p(q_j)=E\iff p\nmid D_r.
\]
In particular the shortest admissible tail always gives equality,
since \(D_0=1,\ D_1=4N\).

Indeed the recurrence resets at multiples of p, so modulo p
\(P_{H+r}(u)=P_p(u)^{d p^{a-1}}P_r(u)\).
Writing \(S_m(t)=P_m(u)^2,\ t=u^2\), Frobenius gives
\(R_j^2=S_p^{d p^{a-1}} S_r\bmod p\).
All terms other than \(t^H S_r\) have degree at most
\(H-p^{a-1}+r<H\). Thus the coefficient of \(t^{H-1}\)
in the divided difference above is \(-S_r(z)\bmod p\).
By the generating function \(P_r(iN)=i^r r!D_r/4^r\),
this is a unit exactly when \(D_r\) is.

For \(1\le h\le H+r<p^{a+1}\), von Staudt-Clausen gives
valuation at least \(-v_p(h)-{\bf1}_{d\mid h}\) for the paired
moment. Only h=H can reach \(-a-1\), since \(H+r<2H\);
there it does, as \(4^H=1\bmod p\). Consequently the integrated
divided difference has valuation at least \(-a-1\), with equality
exactly under the unit condition. Dividing by \(R_j(z)^2\)
adds \(2v_p((H+r)!)+2v_p(D_{2j})\) to the pole order, with
\(v_p((H+r)!)=d(P-1)/(p-1)=(P-1)/2\).
The harmonic part has pole order strictly below E. This proves
both directions, without asserting the size of a strict drop.

## A ternary test at every degree and two global consequences

Write \(m=2j=3l+b\ge4,\ 0\le b<3,\ P=3^a\le m<3P\).
Set \(u=l+{\bf1}_{b=1},\ v=2l+2{\bf1}_{b=2}\). Define
\[
 T_m=\sum_{1\le i\le m/P}\binom{v-1}{iP-1-u}
\]
with out-of-range coefficients zero. The scaled paired correction
satisfies
\[
 3^{a+1}R_j(z)^2((k+1)f-kg)\equiv -T_m\pmod3.
\]
Indeed \(P_2(x)=x^2+1,\ P_3(x)=x(x^2+1)\) modulo 3,
so the square reduces to \(t^u(t+1)^v\). Since \(z=-1\bmod3\),
the divided difference reduces to \(-t^u(t+1)^{v-1}\).
Only moments at \(h=iP,\ i=1,2\) within range can contribute.
Their scaled values are \((-1)^i/(2i)=1\bmod3\), using
\(3B_{2h}=-1\bmod3\) and the sign of the Bernoulli number.
This proves the test, including the case of two tied moments.
The exact rational check for even m from 4 through 242 at
k=2,4,5 gave 102 nonzero residues and 258 zeros.

For \(j\ge6N\) and \(3\nmid T_m\), the correction pole order is
\(2v_3(R_j(z))+a+1\ge 2j-O(\log j)\) by Legendre's formula.
This dominates the harmonic terms. The first hundred prime bands
omit 3 for large j, so the earlier bound improves to
\[
 \log(q_j(\gamma-Z_j))\ge(3S+2\log3)j-5\log C+o(j).
\]
Evaluating the positive series at 5/6 gives
\(\log C/j\le2\log(6/5)+\log(11)/3+o(1)<1.164+o(1)\).
The product thus grows at least as \(\exp(0.029j)\) eventually.
No such conclusion from this test alone holds for zero residues.

At the other end, take \(N/16\le j\le0.068N\), without any
ternary restriction. Combine the first hundred bands (counting
just one power) with the disjoint harmonic primes
\(4j+1<p\le2N\). All exceptions together cost at most
\(\log C\), since each exceptional prime divides C. Hence
\[
 \log(q_j(\gamma-Z_j))\ge2N-(4-S)j-3\log C+o(N).
\]
At 1/30 the series gives
\(\log C/N\le0.136\log30+2\log(31/29)+o(1)<0.596+o(1)\).
The lower bound exceeds \(0.022N\) eventually. Together with
the previous small-degree result this excludes all \(j\le0.068N\).

## Exact coverage of the ternary test

Among the \(P=3^a\) even m in \([P,3P)\), \(a\ge1\), exactly
\(\binom{a+2}{2}\) have \(3\nmid T_m\). Thus even though the
test can certify a linear log denominator, its coverage tends to zero.

Indeed \(u<P\) (the endpoint with \(l=P-1,b=1\) is odd).
Write \(v-1=cP+w,\ 0\le w<P,\ c=0,1\). Modulo 3,
\((1+x)^{v-1}=(1+x^P)^c(1+x)^w\), so summing coefficients
in the class \(P-1-u\bmod P\) gives \(2^c\binom w{P-1-u}\).
No terms are lost since the original polynomial after multiplication
by \(x^u\) has degree \(m-1\). By expanding digit by digit,
nonvanishing means each ternary digit of u plus the corresponding
digit of w is at least two.

Read digits from least to most significant. For \(w=2u-1\bmod P\)
the initial carry is -1. At carry -1 all digits 0,1,2 pass and
give next carries -1,0,1 respectively. At carry 0 only 1,2 pass,
giving 0,1. At carry 1 only 2 passes, giving 1. Therefore:

* For b=0, \(u=l\) has a nondecreasing digit string with nonzero
  last digit and an even number of ones (m is even).
* For b=1, \(u=l+1\) is even and \(v-1=2u-3\). The first digit
  must be 1 or 2; the next carry including the subtraction is
  -1 or 0 respectively. After 1 the rest is nondecreasing with
  an odd number of ones. After 2 the rest consists of ones followed
  by twos, with an even number of ones. These conditions imply
  \(u>P/3\): equality would make u odd.
* For b=2, \(u=l\) starts at carry 1, so only the all-twos
  string works.

The b=0 strings starting with 0 and b=1 strings starting with 1
together count all nondecreasing strings of length a-1 except
the all-zero string, by partitioning on the parity of the ones.
This gives \(\binom{a+1}{2}-1\). The remaining b=0 and b=1
counts are \(\lfloor a/2\rfloor+1\) and \(\lceil a/2\rceil\);
adding the single b=2 case proves the formula.

## Second digit and unique lifts in the dyadic exponent

Keep the ternary notation and put
\[
 F(k)=3^{a+1}R_j(-4^k)^2((k+1)f-kg),\quad
 U=\sum_{1\le i\le m/P}\binom{v-2}{iP-1-u}.
\]
For nonnegative k and positive D, write \(s=v_3(D)\). Then
\[
 F(k+D)-F(k)\equiv 3DU\pmod {3^{s+2}}.
\]
Indeed write \(F(k)=A(z)+kB(z)\) with \(z=-4^k\), using the
scaled moments for f and f-g respectively in the divided difference.
The coefficients of A are 3-integral. Those of B are multiples of
\(3^{a+1}\) since \(v_3(1-4^{-h})=1+v_3(h)\).
The increment of z is \(-3D\bmod 3^{s+2}\) by binomial expansion,
so B contributes nothing to the stated difference modulo this power.
Modulo 3 the square is \(t^u(t+1)^v\) with \(v\ge2\); differentiating
the divided difference in z at -1 gives \(-t^u(t+1)^{v-2}\).
The same two scaled moments as before give \(A'(-1)=-U\bmod3\).
Taylor expansion proves the congruence.

Suppose \(3\mid T_m\). If \(3\mid U\), then \(F(k)=F(0)\bmod9\)
for every k. Thus \(9\nmid F(0)\) certifies an exact one-digit
loss uniformly, and the exclusion for \(j\ge6N\) still applies
since losing one factor of 3 costs only a constant in the log.
If \(3\nmid U\), the congruence gives
\(v_3(F(k+D)-F(k))=1+v_3(D)\). For every \(h\ge1\)
there is exactly one class of k modulo \(3^h\) giving
\(v_3(F(k))\ge h+1\): the map \(F/3\) is an injection and hence
a bijection on that finite ring. Thus correction losses can be
arbitrarily large at a fixed m. This does not imply large losses
when m is comparable to \(2^k\). The exact denominator exponent
of Z is \(2v_3(R_j(z))+a+1-v_3(F(k))\) only guaranteed when
this exceeds the harmonic bound \(\lfloor\log_3(2N)\rfloor\).

For the 120 even m from 4 to 242, 34 have no loss, 35 always
lose one digit, 10 admit unique lifts and 41 always lose at least
two. At m=14 the first four unique classes are 0,3,12,39 modulo
3,9,27,81 respectively, checked directly for all k from 0 to 80.

## Unbounded losses with degree comparable to the sample

Let \(m=2j=3l\) with l even, \(3^a\le m<3^{a+1}\).
Count levels \(1\le s\le a\) for which \(r=l\bmod 3^s\) satisfies
\[
 r\ge a,\qquad 3r+2a<3^s.
\]
Write G for this count. Then \(v_3(F(k))\ge G\) for **every** k.

To see this, expand the recurrence for \(P_m(x)\) as matchings
of a path on m vertices. Unmatched vertices weigh x, and edge i
joining i to i+1 weighs \(-i(i+1)/16\). Split the edge weights
into the base weights 1 for i congruent to 1 modulo 3 and 0
otherwise, plus errors divisible by 3. In two copies of the path
fix e disjoint error edges in total. They touch d triples of
consecutive vertices in the standard partition, \(d\le2e\).
Untouched triples give \(x(x^2+1)\) each. In touched triples the
remaining \(3d-2e\) vertices give a polynomial of that degree
and parity, with integral coefficients. Thus in \(t=x^2\) each
contribution to \(R_j^2\) is a sum of terms
\[
 c\,t^L(t+1)^{2l-d},\qquad v_3(c)\ge e,\quad
 l-e\le L\le l+e .
\]
Here the minimum exponent is at least \((2l-d)/2\), and the
maximum is \(l+d-e\).

Terms with \(e\ge G\) can be dropped modulo \(3^G\). For the
others expand the divided difference at \(z=-4^k\) by dividing
successively by \(t+1\). Up to multiples of \(3^G\) the terms are
\[
 -c(z+1)^b t^L(t+1)^{2l-d-1-b},\qquad 0\le b<G-e.
\]
Indeed \(2l-d\ge G-e\) and the remaining polynomial quotient
has the factor \((z+1)^{G-e}\).

At index \(h-1\) the binomial is \(\binom{2l-d-1-b}{h-1-L}\).
Ignore zero coefficients. At every counted level with \(3^s\mid h\)
the lower argument modulo \(3^s\) is \(3^s-1-r-(L-l)\), strictly
larger than the upper residue \(2r-d-1-b\). Both expressions are
in range since \(d+1+b\le2a,\ |L-l|\le e<a\).
Thus Legendre's factorial formula gives one power of 3 at each
such level. At most \(a-v_3(h)\) counted levels are missed, and
the scaled paired moment itself supplies at least that many powers.
Summing proves the claim.

For large a choose the least odd integer \(w\ge a\), and take
\(l=3^{a-1}+w,\ j=3l/2,\ k=\lfloor\log_2 j\rfloor\).
Then \(N\le j<2N\) and every \(s\le a-1\) with
\(3^s>3w+2a\) counts. Hence
\[
 v_3(F(k))\ge a-1-\lfloor\log_3(3w+2a)\rfloor.
\]
In particular the loss is unbounded even with comparable parameters.
The exponent in the final denominator is at most
\(2v_3(R_j(z))+a+1-G\) on this sequence for large a, since the
harmonic pole order is only \(O(a)\) and the factorial in the
evaluation contributes order proportional to j. The guaranteed
saving is logarithmic in j, not a linear saving in log denominator.

## Exact loss for ternary digits zero and one

Let \(m=2j=3l\) as above, with l even, ternary digits only 0 and 1,
\(d_0=v_3(l),\ 3^{d_0}\ge a\). Write W for the digit sum of l.
Then for every k
\[
 v_3(F(k))=G=a-d_0-W.
\]
Indeed among levels \(d_0<s\le a\), precisely those with digit
zero at position s-1 count: then \(3^{d_0}\le r\le
(3^{s-1}-3^{d_0})/2\). The previous argument works modulo
\(3^{G+1}\) as well for all terms with \(1\le e+b\le G\):
the same G levels give at least G powers **besides** the e+b
from the errors and z shift. The residue bounds still hold since
\(d+1+b\le2G+1\le2a\). Terms with larger e+b already vanish.

For the untouched term the quotient at -1 is
\(-t^l(t+1)^{2l-1}\). In each summand one may replace the
scaled moment by \(3^a(-1)^h/(2h)\) modulo one extra power
relative to that moment, by the Bernoulli denominator formula.
The same borrow estimate therefore gives
\[
 F(k)\equiv \frac{3^a}{2}\sum_{i=0}^{2l-1}
 \frac{(-1)^i\binom{2l-1}{i}}{l+1+i}
 =\frac{3^a}{4l\binom{3l}{l}}\pmod{3^{G+1}}.
\]
The integral of \(x^l(1-x)^{2l-1}\) gives the equality.
Legendre's formula gives \(v_3\binom{3l}{l}=W\), since doubling
l causes no carries. Thus the residue has exactly valuation G.

### Arbitrary digits with a long zero suffix

Assume only \(D=3^{d_0}\ge 3a\), allowing digits 2. Replace G by
\[
 G'=a-d_0-v_3\binom{3l}{l}.
\]
At each level \(d_0<s\le a\) set \(Q=3^s,\ r=l\bmod Q\),
\(y=2l\bmod Q\). Both r and y lie in \([D,Q-D]\).
There is a carry for \(l+2l\) exactly when \(r+y\ge Q\).
There are no carries outside these levels. Thus exactly G' levels
have \(r+y\le Q-D\). On each of them with \(Q\mid h\), the
binomial arguments above have residues \(y-d-1-b\) and
\(Q-1-r-(L-l)\), respectively. The latter is larger, since
\(|L-l|\le a,\ d+1+b\le 2a+1\le D\).
The entire argument including the beta integral therefore applies
with G' in place of G. For \(G'=0\) only the untouched term is
needed. This proves the exact valuation for arbitrary such l.

In either case, provided \(2N<3^{m-2a}\), Legendre's formula yields
\[
 v_3(q_j)=m-s_3(l)+1+d_0+v_3\binom{3l}{l}+2v_3(C_j(N)),
\]
where \(s_3\) denotes digit sum. Indeed \(s_3(l)\le2a\), so the
harmonic pole order is strictly smaller. In particular the earlier
exclusion for \(j\ge6N\) applies since the 3-part still contributes
at least \(2j-O(\log j)\) powers.

## Simultaneous small-prime obstruction

Let p be odd, \(d=(p-1)/2,\ s=(-1)^d,\ m=2j=pdL\).
Set \(B=(p-1)L,\ a=\lfloor\log_p(pL)\rfloor,\ t_0=v_p(L)\),
\(D=p^{t_0}\). Suppose \(D\ge 2a+2\). Then for
\(Y=(k+1)f-kg,\ z=-4^k\),
\[
 F_p=p^{a+1}R_j(z)^2Y\equiv
 \frac{p^a}{2dB\binom{pL}{L}}\pmod {p^{G+1}},
 \qquad G=a-t_0-v_p\binom{pL}{L}.
\]
In particular \(v_p(F_p)=G\). The scaled moments with \(d\nmid h\)
are multiples of \(p^{a+1}\) by the power-sum argument in
gamma_dyadic_binet.md for integrality of \(B_{2h}/(2h)\).
For \(d\mid h\) they equal \(p^a(-1)^h/(2h)\) up to one
extra relative power of p, since \(4^h=1\bmod p\).

Partition each of the two matching paths into blocks of p vertices.
Each chosen edge crossing a boundary supplies a factor p. After
fixing these edges, each untouched block has matching polynomial
\(x(x^{2d}-s)+pE(x)\), by the recurrence modulo p; E has
p-integral coefficients. Expand this sum in each such block.
If the number of boundary edges plus selected E terms is e,
at most \(c\le2e\) blocks are affected. In the variable \(t=x^2\)
we get terms
\[
 C t^{dL+\delta}(t^d-s)^{B-c},\quad
 v_p(C)\ge e,\qquad -e\le\delta\le2de .
\]
Indeed the unaffected blocks supply \(B-c\) powers of x,
and the remaining degree in x is at most pc, with the required
parity since the product is even.

Since \(z^d=s\bmod p\), expand the divided difference in powers
of \(z^d-s\). Modulo \(p^{G+1}\) the terms are
\[
 -C(z^d-s)^b t^{dL+\delta}(t^d-s)^{B-c-1-b}
 \sum_{r=1}^d t^{r-1}z^{d-r},\qquad e+b\le G.
\]
This follows by telescoping powers of \(t^d-s\); the leftover
quotient of the monomial has the factor \((z^d-s)^{B-c}\),
and \(B-c>G-e\) for \(e\le G\). At index \(h=dH\) (moment
of degree h-1), the binomial is
\(\binom{B-c-1-b}{H-1-L-\eta}\), where r is uniquely determined
by \(d\mid\delta+r\), and \(\eta=\lfloor\delta/d\rfloor\)
satisfies \(|\eta|\le2e\).

Exactly G levels \(t_0<i\le a\) have no carry for \(L+B\)
by Legendre's formula. At such a level put \(Q=p^i\),
\(u=L\bmod Q,\ v=B\bmod Q\). Both residues lie in
\([D,Q-D]\) and \(u+v\le Q-D\). If \(Q\mid H\), the lower
binomial argument has residue \(Q-1-u-\eta\), larger than
the upper residue \(v-c-1-b\), since \(D\ge2a+2\).
Consequently the binomial and scaled moment together supply
at least G powers, as the moment supplies \(a-v_p(H)\).
Only \(e=b=0\) survives, and the scaled moments there can be
replaced by their leading terms. Since \(s^L=1\) and B is even,
the result is
\[
 \frac{p^a}{2d}\sum_{i=0}^{B-1}
 \frac{(-1)^i\binom{B-1}{i}}{L+1+i}
 =\frac{p^a}{2dB\binom{pL}{L}},
\]
as claimed. Thus if \(2N<p^{2v_p(m!)+1}\), the harmonic part
cannot cancel the pole and
\[
 v_p(q_j)=2v_p(m!)+2v_p(C_j(N))+1+t_0+v_p\binom{pL}{L}.
\]

In particular take \(m=n!\) and \(N=O(m)\). Every fixed odd p
eventually satisfies all hypotheses since \(v_p(n!)\) grows
linearly in n whereas a is \(O_p(n\log n)\) and D is exponential
in n. For every finite set S of odd primes,
\[
 \liminf_{n\to\infty}\frac{\log q_j}{m}
 \ge\sum_{p\in S}\frac{2\log p}{p-1}.
\]
The right side is unbounded as S increases, by divergence of the
prime reciprocal sum. Thus \(\log q_j/m\to\infty\). Evaluating
the positive series at 1/2 gives
\(\log C_j(N)\le m\log2+2N\log3+\log(4/3)\).
The shared lower error bound now gives
\(\log(q_j(\gamma-Z_j))/m\to\infty\).
For \(N>8m\) the previous small-degree exclusion already gives
divergence of the product. Hence factorial m cannot succeed at
any dyadic scale as n grows. This does not cover arbitrary m.

## Fixed positive shifts of factorial degrees

Keep the preceding notation for the core \(M=pdL\) (even), but
now use \(m=2j=M+r\) with r even and \(0<r<d\). Put
\(A_r(t)=P_r(\sqrt t)^2\). Then
\[
 p^{a+1}R_j(z)^2Y\equiv
 A_r(z)\frac{p^a}{2dB\binom{pL}{L}}\pmod {p^{G+1}} .
\]
Indeed the index bound for \(H=h/d\) is unchanged. Append r
vertices to each matching path. The new boundary edge has weight
divisible by p, and the tail polynomial without a boundary edge
reduces to \(P_r\) modulo p by periodicity. Count a crossing at
this boundary as an error just as before. The possible shifts now
satisfy \(-e\le\delta\le2de+r\), hence still
\(|\lfloor\delta/d\rfloor|\le2e\). Every borrow estimate is
unchanged. At zero errors a monomial of degree i in the tail square
has \(0\le i\le r<d\), so the unique term in the geometric sum
selecting a pole is \(t^{d-i-1}z^i\). Thus the leading sum is
multiplied by exactly \(A_r(z)\) modulo one relative power of p.
When this is a unit the same exact denominator formula holds,
using m in the factorial and j in C, and M for the core parameters.

For every fixed positive even r there is a positive-density set
of primes for which the unit condition holds for **all** k.
Indeed \(P_r\) is the characteristic polynomial of the real
symmetric tridiagonal matrix with zero diagonal and off-diagonals
\(\sqrt{i(i+1)}/4\) for \(1\le i<r\), by determinant expansion.
All roots are real and none is zero by the recurrence at zero.
Thus \(P_r(\mathrm i X)\in\mathbb Q[X]\) has no real roots.
In its splitting field complex conjugation acts without fixed
points on the roots. By the Chebotarev density theorem the primes
with Frobenius in this conjugacy class have positive density.
Outside finitely many bad primes the polynomial has no root
modulo any such prime, by the Frobenius factorization criterion
(apply it to the squarefree part after clearing denominators).
See [Lenstra, The Chebotarev Density Theorem](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf).

Discarding the finitely many primes with \(d\le r\), the sum of
reciprocals still diverges by partial summation. The preceding
finite-set argument on this subset therefore proves the same
divergence of \(q_j(\gamma-Z_j)\) for \(2j=n!+r\), uniformly in
the dyadic scale. This also handles bounded nonnegative even
shifts varying with n by taking a finite union. It does not give
uniformity for unbounded shifts or for negative shifts.

## Negative shifts of factorial degrees

Use the core \(M=pdL\) and notation of the simultaneous obstruction,
but \(m=M-r\), r positive even, \(p>\max(r,10)\),
\(t_0\ge3,\ D>4a+20\). If the coefficient of x in \(P_{p-r}\)
is a p-unit, then
\[
 v_p(p^{a+1}R_j(z)^2Y)=G+2 .
\]
Indeed on each path take \(dL-1\) full blocks and one short
block of length p-r. Include the two short blocks in c, so
\(2\le c\le2+2e\). The earlier expansion now has
\(-1-e\le\delta\le dc-r\) by degree and the number of remaining
full blocks. Use it through \(e+b\le G+2\); the G borrow levels
still apply since \(|\eta|\le 2e+2\) and \(c+1+b\le2a+7\).
Only \(e+b\le2\) needs further analysis.

For \(\eta\ge0\), we have \(\eta<c\). At each of the first three
levels \(Q=p^i\), both L and B vanish modulo Q. When Q divides H
the lower and upper residues are \(Q-1-\eta,Q-c-1-b\),
so all three levels supply additional powers (by the moment
when Q does not divide H). For \(\eta<0\) we necessarily have
\(\eta=-1\) since \(d\ge5\). At level \(i=t_0+1\), the residues
of L and B sum to Q, so the lower and upper residues when Q
divides H are \(Q-u,Q-u-c-1-b\). This gives one extra power.

With no errors both odd tails supply x, so \(\delta\ge0\).
Thus only \(e=1,b=0,\delta<0\) remains. An E error still gives
x by parity. A crossing between two full blocks leaves two
segments of length p-1; the right segment's constant term is
zero modulo p since its unique perfect matching uses the last
edge of index -1 modulo p. Thus this crossing cannot contribute:
negative shift requires both constants and both tail linear terms.
Only a crossing into a short block remains. It has index \(M-p\)
and valuation one. The two remaining even segments have unit
constant terms: the left uses edges with residues 1,3,...,p-2,
the right uses 2,4,...,p-r-1. The opposite tail contributes its
linear coefficient. The two path choices add, giving a coefficient
of valuation one with \(c=3,\delta=-1\).

The geometric sum gives the unit \(z^{d-1}\). Up to sign, this
coefficient and the geometric unit, the beta integral now has
parameters \(L,B-3\) instead of \(L+1,B\). Its ratio to the old
integral is
\[
 p\prod_{i=1}^3\frac{pL-i}{B-i},
\]
of valuation one. Leading moment substitution is valid modulo
\(p^{G+3}\) by the extra level above. This proves the claim.
Here moments with \(d\nmid h\) are harmless since \(a+1\ge G+3\).

For \(M=n!\) and \(r=2,4,6,8,10\), take the primes from 11
through 1600 with nonzero linear coefficient as above. The interval
calculation check_negative_shifts, propagating just the constant
and linear coefficients in the recurrence, gives respective lower
bounds 9.70, 9.24, 9.61, 9.47, 9.55 for the sums of
\(2\log p/(p-1)\). For \(N\le8m\) the local pole is
\(2v_p(R_j(z))+a+1-G-2\ge 2v_p(m!)\), larger than the harmonic
pole eventually. Hence \(\log q_j>9.1m\) eventually. Meanwhile
evaluation at 1/32 gives
\[
 2\log C_j(N)\le 2m(\log32+16\log(33/31))+O(1)<9m
\]
eventually. The error lower bound loses only polynomial factors,
so the product diverges, and \(N>8m\) is already excluded by the
small-degree argument. This proves the exclusion for these five
negative shifts, without assuming a density of qualifying primes.

## A growing interval of negative shifts

For every sufficiently large n, among the positive even
\(r\le n/10^6\) at most one can give
\(q_j(\gamma-Z_j)\le1\) at **any** dyadic sample, with
\(2j=n!-r\). The possible exception is common to all samples.

Use \(n/10^5<p\le n/5\). For these primes the core \(M=n!\)
is divisible by \(pd\), and \(t_0=v_p(M)-1\ge4\).
Uniformly \(a=O(n)\), so \(D\ge p^4>4a+20\) eventually.
Write \(W_n(r)\) for the sum of \(2\log p/(p-1)\) in this
interval over primes with \([x]P_{p-r}\ne0\bmod p\).
For \(N\le8m\), Legendre's estimate
\(v_p(m!)=m/(p-1)+O(\log m/\log p)\) and the negative-shift
pole formula give \(\log q_j\ge m W_n(r)-O(n\log m)\).
Thus \(W_n(r)>9.1\) suffices uniformly by the preceding error
bound, and larger N are excluded independently.

For odd \(b<p\), the linear coefficient of \(P_b\) is a unit
multiple modulo p of \(1+1/3+\cdots+1/b\). Indeed, in the
coefficient formula for \(P_b(\mathrm i X)\) the series is
\((1-w^2)^{-1}\exp(4X\sum_{h\ge0}w^{2h+1}/(2h+1))\);
the prefactor involving \(b!/4^b\) is a unit. For two shifts
\(r<s\), simultaneous vanishing therefore implies
\[
 p\mid\operatorname{numer}\left(\sum_{i=r/2}^{s/2-1}1/i\right),
\]
by subtracting the odd sums and reducing \(1/(p-2i)\) modulo p.

Put \(J=\lfloor n/(2\cdot10^6)\rfloor\). The numerator is
positive and at most \((1+\log J)\operatorname{lcm}(1,\ldots,J)\),
of log at most \(J+o(n)\) by the prime number theorem. Thus
the jointly bad primes have weight at most
\(2(J+o(n))/(n/10^5-1)=0.1+o(1)\). By partial summation
the full weight is \(2\log(20000)+o(1)\). Consequently
\[
 W_n(r)+W_n(s)\ge 2\log(20000)-0.1+o(1)>18.2.
\]
At most one shift can fail the sufficient test.

In fact the same test \(W_n(r)>9.1\) excludes that r for **all**
later factorials \(n'!\), \(n'\ge n\), using the original prime
interval. Indeed write \(x=n'/n\ge1\). Then
\(D\ge(n/10^5)^{5x-2}\) while
\(a=O(nx(1+\log x))\), so the long-suffix condition holds
uniformly (for large n the displayed lower bound on D is at
least \((n/10^5)^3 x^2\)). Legendre's total error is
\(O(n\log m)=o(m)\) for \(m=n'!-r\), and harmonic dominance
continues to hold. Hence in the entire union over later factorials
and samples at most one r in the original interval can succeed.
In particular, if there are two distinct fixed positive even
shifts each succeeding infinitely often, taking n sufficiently
large gives a contradiction. This does not exclude one persistent
shift or a sequence of exceptions escaping each preceding interval.

## A second prime interval with a linear sample test

Let \(p<r<2p\), r even, \(p\ge11\), and retain the core
\(M=pdL,\ m=M-r,\ t_0\ge3,\ D>4a+20\) above. Then
\[
 v_p(p^{a+1} R_j(z)^2Y)\ge G+1
\]
for **every** dyadic sample. In fact split each path into
\(dL-2\) full blocks and an even tail of length \(2p-r\).
Counting four missing full blocks in c gives
\(4\le c\le4+2e,\ -2-e\le\delta\le dc-r\). As before the
G levels give G powers since the residue margins D dominate
all shifts through \(e+b\le G+1\). For \(e+b\le1\), either
\(0\le\eta<c\), giving at least two extra powers at the first
two levels, or \(\eta=-1\), giving one extra at level \(t_0+1\).
Consequently only \(e=b=0,\eta=-1\) contributes modulo
\(p^{G+2}\), and leading moment substitution is valid there.

The zero-error term is
\(t^{dL-2}(t^d-s)^{B-4}P_{2p-r}(\sqrt t)^2\) modulo one
relative power. The negative shifts are -2 and -1. Write the
tail square's constant and linear coefficients as \(c_0,c_1\).
The geometric factors are \(z^{d-2},z^{d-1}\), respectively.
Both terms use the same beta parameters \(L,B-4\), with ratio
\(p\prod_{i=1}^4(pL-i)/(B-i)\) to the original integral, of
valuation one. Equality therefore holds exactly when
\(c_0+c_1z\ne0\bmod p\). The constant is a unit by the perfect
matching of the even tail. This leaves at most one bad z modulo p.

Suppose \(M=n!,\ r\to\infty,\ r\le n/5\) is even. For each
such degree, eventually at most one sample with \(x=j/N\ge5.5\)
can satisfy \(q_j(\gamma-Z_j)\le1\). Indeed \(x\ge12\) is
already excluded. Two distinct candidates would therefore have
ratios x and 2x, with \(5.5\le x<6\). Their z values differ
by a factor of four, so at every prime \(r/2<p<r\) at least
one satisfies the unit test. The long-suffix condition holds
uniformly since \(v_p(M)-1\ge n/p-2\) and
\(a=O(n\log n/\log p)\): for \(p\ge\sqrt n\) use
\(D\ge p^4\), and otherwise use \(D\ge p^{\sqrt n-2}\).
Consequently these primes contribute at least
\((2\log2+o(1))m\) to the sum of log denominators, by partial
summation and Legendre's formula, with harmonic poles negligible.

For either ratio y, positivity at \(y/(y+1)\) gives
\(\log C/m\le f(y)+o(1)\) with
\(f(y)=\log(1+1/y)+\log(2y+1)/y\), decreasing. Success
requires \(\log q_j/m\le 2f(y)+o(1)\). At the larger ratio
the first hundred bands, disjoint from the primes below r,
already cost at least \(1.8261-3f(11)+o(1)\) in these units.
Thus the available sum for the new primes is at most
\(2f(5.5)+5f(11)-1.8261+o(1)<1.28+o(1)\), less than
\(2\log2\). This proves the claim, not exclusion of a single sample.
