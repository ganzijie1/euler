# A rational residue test from Binet's integral

Let \(n=2^k,\ k\ge3,\ L_n=\operatorname{lcm}(1,\ldots,n)\). Define
\[
 T_n=\sum_{j=0}^{2n-1}\frac{2}{(2j+1)3^{2j+1}},\qquad
 A_n=H_n-kT_n-\frac1{2n}+\sum_{j=1}^n\frac{B_{2j}}{2j n^{2j}}
       -\frac{k}{81^n},\qquad
 W_n=\frac{k}{81^n}+\frac4{5^{2n+2}}.
\]
Then \(A_n<\gamma<A_n+W_n\). Indeed the geometric tail of
the atanh series gives \(0<\log2-T_n<81^{-n}\).
In Binet's formula the correction to \(H_n-\log n-1/(2n)\) is
\[
 2\int_0^\infty\frac{t}{(n^2+t^2)(e^{2\pi t}-1)}\,dt.
\]
The finite geometric expansion through n terms leaves a positive
remainder (n even) smaller than the first omitted term in magnitude.
For \(m=2n+2\) this is
\(2\zeta(m)m!/[m(2\pi n)^m]<4/5^m\), using
\((m!)^{1/m}\le(m+1)/2<2\pi n/5\) for \(n\ge8\).

The test is
\[
 0<\{L_n A_n\}<1-L_n W_n .
\]
Here the harmonic term disappears modulo one. A pass excludes
every denominator dividing \(L_n\). Infinitely many passes are
equivalent to irrationality: for the converse, if all late tests
fail, each closed interval contains a point of \(L_n^{-1}\mathbb Z\).
Two successive such points lie on the finer grid and differ by less
than \(W_n+W_{2n}<1/L_{2n}\), so they coincide. The constant tail
then converges to gamma. The width inequality follows from
\(L_{2n}\le16^n\) by substitution (use \(k\le n\)); indeed
\(L_{2s}/L_s\mid {2s\choose s}\) by counting prime powers in
\((s,2s]\), and iteration on dyadic scales gives the bound.

The script gamma_dyadic_binet.py passes for k=3 through 9.
At n=512 the residue interval is inside (0.726645,0.726646).
Separately, the smallest denominator in the closed unscaled interval
has 359 decimal digits. The script exhibits a fraction and checks
that the closest fraction to the midpoint with any smaller denominator
is outside the interval. Neither finite check proves infinitely many
passes; this requires controlling the residues, not just the widths.

## Prime-power jumps

For \(k\ge7,\ n=2^k\) put
\[
 T=\sum_{d=33,35,\ldots,63}\sum_{j=1,3,\ldots,n/2-1}\frac2{jd^j},
 \quad E=48k/33^{n/2+1},\quad s_n=E+4/20^{n/2-2},
\]
\[
 c_n=-kT-1/(2n)+\sum_{j=1}^{n/4-2}B_{2j}/(2j n^{2j})-E-s_n,
 \quad a_n=H_n+c_n,\quad U_n=\lceil L_n a_n\rceil .
\]
The logs of \((d+1)/(d-1)\) telescope to log 2; each omitted
tail is below \(3/33^{n/2+1}\). The even Binet truncation has
first omitted order \(m=n/2-2\), with \((m+1)/(4\pi n)<1/20\).
Thus \(s_n<\gamma-a_n<2s_n\). Also \(2s_{2n}<s_n\) and
\(2L_ns_n<1/8\) by substitution using \(L_n\le4^n\)
(both terms of \(2\cdot4^ns_n\) decrease from n=128).

Write \(R_n=L_n/L_{n/2}\), a squarefree product over precisely
those primes with \(n/2<p^a\le n\) for some positive a. For each,
\[
 U_n\equiv L_n/p^a+\lceil L_n c_n\rceil\pmod p
\]
since only that one harmonic denominator reaches valuation a.
For \(p>n/2\) even \(L_nc_n\) vanishes modulo p before rounding:
all explicit denominators avoid p, and the Bernoulli recursion
up to index \(n/2-4\) divides only by integers smaller than p.
This does NOT imply its ceiling vanishes modulo p.

**Criterion.** Gamma is irrational iff infinitely many dyadic n
have at least one nonzero residue above. Indeed for rational gamma,
eventually \(L_{n/2}\gamma\) is integral and \(U_n=L_n\gamma\).
Conversely if \(R_n\mid U_n\) for all late n then
\[
 0<U_n/R_n-L_{n/2}a_{n/2}
 < 1/R_n+2L_{n/2}s_{n/2}<1
\]
by strict increase of the lower bounds and \(R_n\ge2\).
So \(U_n/R_n=U_{n/2}\), making \(U_n/L_n\) eventually constant
with limit gamma. This proves the criterion, not nonvanishing.

The exact jumps(k) check at n=128,256,512 finds respectively
no zero residues, just the zero at p=2, and no zero residues.

## What the unrounded residues cannot determine

Write \(a_n=N/D\) in lowest terms, \(t=n/2-4\), and
\(M=L_n^{\max(1,\lfloor k/8\rfloor)}\). Then
\[
 v_2(D)=kt+3,\qquad \operatorname{rad}(D)\mid L_n .
\]
Indeed \(2B_j\) is a 2-adic unit at every positive even j.
Induct in the Bernoulli recursion: after doubling, the constant
term is even, the index-one term is odd, and the intervening
even-index binomial coefficients sum to \(2^j-1-(j+1)\), even.
The divisor j+1 is odd. Thus the last correction has denominator
valuation \(kt+1+v_2(t)=kt+3\); earlier corrections have at most
\(k(t-2)+1+k\). The harmonic and half terms cost at most k+1,
the log terms have odd denominators, and the slack costs at most
\(2(t+2)\). This proves uniqueness of the extreme term.
The prime support follows directly from the recursion and formulas.

For any real x and all sufficiently large scales there exists
\(a'_n=N'/D\) in lowest terms with
\[
 N'\equiv N\pmod M,\qquad s_n<x-a'_n<2s_n .
\]
Indeed \(M/D<s_n\) eventually: the base-two logarithm of the
mesh is at most \(nk/4-kt-3\) for k at least 8, whereas
\(\log_2 s_n\ge 2-(t+2)\log_2 20\).
Take \(N'=N+M(\lceil(D(x-s_n)-N)/M\rceil-1)\), the last
admissible numerator strictly below the upper endpoint. Every
prime of D divides M, so reduction cannot change D.

Consequently even the full sequence of these numerator residues,
exact denominators and one-sided error bounds relative to an
unknown limit permits both rational and irrational limits. The
prime-power jump argument applies to the controls with
\(c'_n=a'_n-H_n\); its two possible outcomes both occur.
The controls do not preserve the Binet identity or the specific
Bernoulli sum. Any proof using those identities must exploit more
than these modular data and error bounds.

## Two-scale test with no logarithm

Keep \(n=2^k,\ k\ge7\), but now use \(L=L_{2n}, R=L/L_n\). Put
\[
 f(x)=-1/(2x)+\sum_{j=2,4,\ldots,n-2}B_j/(jx^j),\quad
 c=(k+1)f(n)-kf(2n),\quad h=(k+1)H_n-kH_{2n}.
\]
For \(Y=h+c\) the log terms cancel. The odd number of Binet terms
gives an upper approximation at each argument. The absolute remainder
at 2n is at most \(2^{-(n-2)}\) times that at n by comparing the
geometric remainders pointwise. Hence
\[
 0<Y-\gamma<12(k+1)17^{-n}
\]
by the first omitted term, \(n!\le en(n/e)^n\) (integrate log),
and \(2\pi e>17\). In particular \(L(Y-\gamma)=o(1)\).

Write \(Lc=C/D\) in lowest terms. Then
\[
 D=2^{(k+1)(n-3)+2-v_2(k)} .
\]
At 2 the last term from 2n has exactly this denominator exponent,
by the parity argument above. Earlier terms there cost at most
\((k+1)(n-4)+1+k-(k+1)\), and terms at n at most
\(k(n-2)+1+k-(k+1)\), both strictly smaller.

For odd p the averages of j-th powers over \(0\le i<p^r\)
tend p-adically to \(B_j\) by the power sum polynomial. The sums
are divisible by \(p^{r-1}\) by lifting residues one level at a time.
If \(p-1\nmid j\), choose a unit u with \(u^j-1\) a unit. Multiplying
the indices by u permutes them modulo \(p^r\); changing representatives
changes powers by multiples of \(p^{r+v_p(j)}\) for sufficiently large r
by binomial expansion. Hence \(B_j/j\) is p-integral in this case.
Otherwise its denominator costs at most \(p^{1+v_p(j)}\le pj/(p-1)
<2n\), cleared by L.

Set \(J=C\bmod D\) in \([0,D)\), \(V_n=\lfloor LY\rfloor\).
For every prime power \(n<p^a\le2n\) one has
\[
 V_n\equiv \lfloor C/D\rfloor-kL/p^a\pmod p.
\]
Only that denominator contributes to \(Lh\) modulo p.
For \(p>n\), \(p\mid C\) since all Bernoulli indices are below p-1,
so \(V_n\equiv0\bmod p\) iff \(J\equiv-kDL/p\bmod p\).

Gamma is irrational iff \(R\nmid V_n\) infinitely often.
Indeed Y decreases eventually: writing \(b_n=2\zeta(n)(n-1)!/(2\pi n)^n\),
the first omitted magnitude, the next magnitude divided by it
is at most \(n(n+1)/(2\pi n)^2<1/10\). Thus the integral bounds
give \(0.9b_n<Y-\gamma<(k+1)b_n\), and \(b_{2n}/b_n\le(2\pi)^{-n}\)
by the factorial product. When R divides \(V_n\), the integer
\(V_n/R\) lies below \(L_n Y_{\rm prev}\) by less than
\(1/R+L_n(Y_{\rm prev}-\gamma)<1\) eventually, hence equals
\(V_{n/2}\). Eventual divisibility forces a constant rational
tail after division by L. Conversely rational gamma gives
\(V_n=L\gamma\) eventually, divisible by R.

Thus one failure of the J congruence for a prime above n at
infinitely many scales suffices. No such infinitude is shown.
The paired_bits check verifies the identities for n=128,256,512;
the leading zero counts of J padded to log2 D bits are 2,0,2.

## Recovering the missing prime powers with two multipliers

Index the preceding quantities by n and put
\[
 P_n=\prod_{n<p\le2n}p,\quad Q_n=R_n/P_n,\quad M_n=Q_{2n},
 \qquad z_n=L_{2n}Y_n=V_n+J_n/D_n.
\]
Here \(Q_n\ge2\) from the power of two. Also \(M_n<P_n\)
eventually: its primes are at most \(2\sqrt n\), so its log is
\(O(\sqrt n\log n)\), whereas \(\log P_n\sim n\) by the prime
number theorem.

**Equivalence.** Gamma is irrational iff infinitely many dyadic n
admit \(m\in\{1,M_n\}\) and a prime \(n<p\le2n\) with
\[
 (mJ_n\bmod D_n)\not\equiv -mkD_n L_{2n}/p\pmod p .
\]
Indeed the test detects precisely \(p\nmid\lfloor mz_n\rfloor\)
by the earlier harmonic calculation with multiplier m. For rational
gamma, both floors equal \(mL_{2n}\gamma\) eventually because
\(M_n L_{2n}(Y_n-\gamma)\le M_n\,12(k+1)(16/17)^n=o(1)\).
Both are then divisible by \(P_n\).

Conversely suppose both floors are divisible by \(P_n\) at all
late scales. Their integer difference after subtracting \(M_nV_n\)
from the second is in \([0,M_n)\), hence zero. Thus
\(\{z_n\}<1/Q_{2n}\). The integer
\[
 V_{2n}-R_{2n}V_n=
 \lfloor R_{2n}\{z_n\}-L_{4n}(Y_n-Y_{2n})\rfloor
\]
is strictly below \(P_{2n}\) by monotonicity. For the lower bound
one must not assume \(L_{4n}(Y_n-Y_{2n})=o(1)\).
Instead use \(V_n\le L_{2n}\gamma+\epsilon_n\) where
\(\epsilon_n=L_{2n}(Y_n-\gamma)\) and \(Q_{2n}\epsilon_n=o(1)\).
Hence the integer is greater than \(-1-R_{2n}\epsilon_n>-P_{2n}\)
eventually. It is divisible by \(P_{2n}\), so vanishes.
Consequently \(V_n/L_{2n}\) stabilizes and its limit gamma is rational.

**Control for raw floors.** For an arbitrary real target the first
test alone can miss irrationality. Take
\(x=\sum_{n=2^k,\ k\ge7}P_n/L_{2n}\). After multiplication by
\(L_{2n}\) all terms through n are integral multiples of \(P_n\).
The remaining tail lies strictly between \(1/M_n\) and
\(1/M_n+1/R_{2n}\): each successive Q is at least two and
each successive R exceeds two, so sum a geometric majorant.
Thus the fractional part is positive and below one, ruling out
rational x. The first floor is divisible by \(P_n\), but the
scaled floor differs from \(M_n\) times the first by exactly one.
This is not a counterexample involving the specific Binet sum.

## Quantitative cost of a nonzero transition

Let \(F_n\) be the fraction of primes in \((2n,4n]\) not dividing
\(V_{2n}\), and define the signed rational number
\[
 w_n=J_n/D_n-L_{2n}(Y_n-Y_{2n}),\qquad
 d_n=V_{2n}-R_{2n}V_n=\lfloor R_{2n}w_n\rfloor .
\]
Each prime in this band divides the ratio, hence divides the
transition iff it divides \(V_{2n}\). For a nonzero transition,
\[
 \prod_{2n<p\le4n,\ p\mid V_{2n}}p
 \le |d_n|\le 1+R_{2n}|w_n|.
\]
By the prime number theorem the log of the product is
\(2n(1-F_n)+o(n)\), uniformly in the subset since the logs
of all the primes differ by at most log 2. Also
\(\log R_{2n}=2n+o(n)\). Thus if
\(|w_n|\le\exp(-cn+o(n))\) for a fixed positive c, then
on nonzero transitions \(F_n\ge\min(c/2,1)-o(1)\).
In particular negative w with \(R_{2n}|w_n|<1\) forces
the exact transition -1 and failure at every prime.

For the uncorrected fraction, Stirling and the integral estimate give
\[
 0<L_{2n}(Y_n-Y_{2n})\le
 L_{2n}(k+1)b_n=\exp(-(\log(2\pi)-1)n+o(n)).
\]
Consequently if \(J_n/D_n\le\exp(-(\log(2\pi)-1)n+o(n))\)
eventually and gamma is irrational, then
\(\limsup F_n\ge(\log(2\pi)-1)/2=0.4189385\ldots\):
there must be infinitely many nonzero transitions by stabilization.
This conditional statement does not establish either hypothesis.
The exact check_transition runs found 43/43 and 75/75 failures
at n=128 and 256; these samples do not satisfy a demonstrated
asymptotic decay law.

Equivalently put \(a=\log(2\pi)-1\). Then gamma is irrational iff
\[
 \limsup_n n^{-1}\log(J_n/D_n)>-a
 \quad\text{or}\quad \limsup_n F_n\ge a/2 .
\]
If the first alternative fails, the decay hypothesis above holds.
For rational gamma the fraction equals \(L_{2n}(Y_n-\gamma)\)
eventually and every late \(F_n\) vanishes, excluding both alternatives.
Neither alternative has yet been established for gamma.

## Sharpness for the retained data

Set \(S_n=L_{2n}, E_n=S_n(k+1)b_n=e^{-an+o(n)}\).
Starting at a sufficiently large dyadic scale, take \(t_n\) to
be the longest initial product of consecutive primes in \((2n,4n]\)
in increasing order not exceeding \(R_{2n}E_n/n^k\). The budget
has log \((2-a)n+o(n)\); the full product has log \(2n+o(n)\).
The next prime costs at most \(\log(4n)\) in log size, so
\(\log t_n=(2-a)n+o(n)\). Alternatively take every \(t_n=0\).

Start with \(A_n=0\) at the first scale and recurse by
\(A_{2n}=R_{2n}A_n+t_n\). The limit x of \(A_n/S_n\) exists:
\[
 S_n x-A_n=t_n/R_{2n}+O(e^{-(2+2a)n+o(n)}).
\]
Indeed the next tail term is bounded by \(E_{2n}/R_{2n}\)
and subsequent terms decrease at least geometrically in the
upper bound. For positive digits the left side is strictly between
zero and one eventually, excluding rational x. The zero control
has x=0. In the positive case the fraction of primes in the band
not dividing \(A_{2n}\) tends to \(a/2\), since the dividing
primes are exactly the factors of \(t_n\).

To include the local restrictions put \(s=P_n2^{-6n}\) and
round down
\[
 A_n+S_n(Y_n-Y_{2n})+t_n/R_{2n}
\]
onto the lattice \(S_nY_n+s\mathbb Z\), obtaining \(S_nY'_n\).
The floor is \(A_n\): the positive middle correction is comparable
to \(E_n\) by the integral bounds, while \(s=e^{(1-6\log2)n+o(n)}\).
In fact
\[
 S_n(Y'_n-x)=S_n(Y_n-\gamma)+O(e^{-3n})
\]
by the tail estimate and \(S_n(Y_{2n}-\gamma)\le E_{2n}/R_{2n}\).
The fractional parts therefore match the scaled Binet error to
relative accuracy \(O(n^{-B})\) for every fixed B, in both controls.
The dyadic denominator stays exactly \(D_n\): the numerator change
is divisible by \(P_n D_n/2^{6n}\), an even integer eventually.
Thus all but at most 6n of the \(\log_2 D_n\) low-to-high bit
positions are protected from change, as are the unrounded numerator
residues modulo the upper prime band.

This attains the conditional bound for these data, not necessarily
for the actual Bernoulli sum. Neither control imposes the exact
Binet identity. The linked finite checks give 23/43 and 36/75
nondividing primes for the positive control.

## Rigidity across overlapping truncation windows

Replace the coefficients \(B_j/j\) in the paired sum by any fixed
real sequence \(c_j\) on even positive indices. Keep the harmonic
and half terms unchanged. Write \(Y_{n,r}(c)\) for truncation through
even order r. Each coefficient has weight
\[
 W_n(j)=(k+1-k2^{-j})n^{-j}.
\]
If these sums converge uniformly to a common constant x over
\(n/2-2\le r\le n-2\), then \(x=\gamma\). If the convergence
is faster than every inverse power of n, then \(c_j=B_j/j\)
for every j. The genuine sums converge at that rate by the Binet
bound: first omitted orders from n/2 through n have magnitudes
bounded by \(4(2\pi)^{-n/2}\) before the pairing factors.

Indeed let \(u_j=c_j-B_j/j\). For each large even j choose the
unique dyadic m with \(m/2\le j\le m-2\). Adjacent truncations at
j and j-2 give \(|W_m(j)u_j|\le C\) uniformly. Thus at the
left endpoint \(r=n/2-2\) all these indices have \(m\le n/2\),
and \(|W_n(j)u_j|\le C(k+1)(m/n)^j\).
More precisely if J is the first nonzero difference, the sum
of all terms above J is \(o(kn^{-J})\). For fixed \(j\le2J+2\)
this follows directly; up to \(\sqrt n\) bound the remaining
geometric tail by ratio \(2/\sqrt n\) starting at \(2J+4\);
above \(\sqrt n\) use ratio 1/2. Finitely many initial exceptions
to the uniform bound are treated individually.
The difference is therefore asymptotic to \(k(1-2^{-J})u_J n^{-J}\).
It tends to zero, but cannot decay faster than every power.

The left endpoint matters without a separate growth restriction.
If only \(n/2\le r\le n-2\) is observed, prescribe arbitrary
rational shifts \(s_n\). Starting with all other differences zero,
at each dyadic n set
\[
 u_{n/2}=\big(s_n-\sum_{j<n/2}W_n(j)u_j\big)/W_n(n/2).
\]
Later changes are at indices at least n, so every observed order
has exactly shift \(s_n\). This gives a single shared sequence
even for shifts approximating any real constant arbitrarily fast.
The construction does not respect Bernoulli growth or recursion.
The full-window result excludes changing the limit this way;
it does not exclude the original limit itself being rational.

## A shared window at integer resolution

Set \(l_n=15n/16-2,\ r_n=15n/8-2=l_{2n}\) and
\(T_n=15015L_{2n}\), for \(n=2^k,\ k\ge7\).
For the genuine coefficients every \(T_nY_{n,j}\) at even orders
in this window is dyadic. Indeed the odd prime powers needed for
index i are at most \(pi/(p-1)\). For \(p\ge17\) this is below
2n, and for smaller odd primes one extra factor p suffices;
their product is 15015.

For first omitted order \(u n\), Stirling gives the exponential
rate \(g(u)=u(1+\log(2\pi/u))\) in the upper bound on the error,
uniformly on this interval. This function increases there, with
\(g(15/16)>2\) and \(g(15/8)>4\). Thus the full window has
error \(o(1/T_n)\), and the right endpoint has error
\(o(1/T_{2n})\), by the prime number theorem. The old left endpoint
had \(g(1/2)<2\); the first two omitted terms bound its absolute
error above and below up to constant factors after pairing, so
its scaled error actually grows.

Gamma is rational iff there exist a single real sequence c and
integers \(A_n\) satisfying at all sufficiently large dyadic n:
\[
 \max_{l_n\le j\le r_n,\ j\ {\rm even}}
 |T_nY_{n,j}(c)-A_n|<1/4,\quad
 T_{2n}|Y_{n,r_n}(c)-A_n/T_n|<1/4,
\]
\[
 T_{2n}|Y_{n,r_n}(c)-Y_{2n,l_{2n}}(c)|<1/2 .
\]
Necessity follows with the genuine coefficients and \(A_n=T_n\gamma\).
Conversely summing the three bounds gives
\(|A_{2n}-(T_{2n}/T_n)A_n|<1\), hence equality of the rational
centers. Convergence to that constant is faster than any power.
The rigidity proof applies unchanged: the increments now partition
the even indices into \([15m/16,15m/8-2]\), so at the left endpoint
all prior m are at most n/2 and \(m\le16j/15\). Thus the center is
gamma and the coefficients are forced. This excludes alternative
coefficients, not the possibility of the genuine integer centers.

## Finite centers and an interpolation control

For the genuine coefficients the distances of \(T_nY_{n,r_n}\)
to the nearest integer at n=128,256,512, rounded down to
millionths, are 0.108859, 0.421917, 0.068875. Each exceeds
both \(T_n/(4T_{2n})\) and the scaled first omitted bound.
Thus no right-end center exists at those scales, and gamma
cannot have denominator dividing any of those three \(T_n\).
This does not address all sufficiently late windows.

For h consecutive scales starting at \(2^K\), assume
\(2(h+1)\le l_{2^K}\). Given a rational shift s form
\[
 P(X)=s\left(1-\prod_{i=K}^{K+h}(1-4^i X)\right).
\]
Add its coefficient of \(X^j\) to \(c_{2j}\). There is no
constant term and every observed truncation includes the entire
change. Its effect at scale \(2^k\) is
\((k+1)P(4^{-k})-kP(4^{-k-1})=s\).
Thus the common-end differences do not change at all. For
sufficiently late finite blocks choose s rational sufficiently
close to minus gamma: the strict Binet error bounds leave
positive slack in all the finitely many tests with center zero.
For K=7 and h=3, check_finite_fit uses minus the final right-end
approximation and verifies all inequalities exactly. The modified
coefficients depend on the block and need not obey the Bernoulli
recursion. They are not one sequence fitting an infinite tail.

## Near-minimal terms and unrestricted denominators

For even j use the closed interval with endpoints \(Y_{n,j-2}\)
and \(Y_{n,j}\). It contains gamma: the Binet integral remainder
alternates sign at successive even orders, and in the pairing the
2n remainder has magnitude at most \(2^{-(j-2)}\) times the n
remainder at order j-2. This comparison uses the geometric
remainder under the integral, not convergence of the entire series.
The width is exactly
\[
 (k+1-k2^{-j})\,2\zeta(j)(j-1)!/(2\pi n)^j .
\]
Choose j near \(2\pi n\), for example the first even order
at or above 6n whose next width increases. The successive width
ratio is \(j(j+1)/(2\pi n)^2\) times \(1+O(2^{-j})\)
uniformly here, so \(j=2\pi n+O(1)\). By Stirling the width
is \(\exp(-2\pi n+o(n))\).

Let \(q_n\) be the least denominator of a rational in this interval,
with no divisibility restriction. Then
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 \limsup_{n=2^k}\frac{\log q_n}{n}\ge 2\pi/3 .
\]
Indeed rational gamma gives bounded denominators. Otherwise the
selected fractions must differ at infinitely many successive pairs
since their limit is gamma. At each change their separation is at
least \(1/(q_n q_{2n})\) and at most the sum of the widths.
Thus \(\log q_n+\log q_{2n}\ge 2\pi n-o(n)\) on those pairs,
giving the stated limsup. No infinite sequence of changes is proved.

The exact check_optimal_pair calculation at n=128,256,512 uses
j=804,1608,3218 and finds least denominators of 175,350,699 digits.
It exhibits a rational inside and checks that even the closest
rational to the midpoint with smaller denominator is outside.
In particular any reduced denominator of gamma is at least
\(10^{698}\). This is only a finite exclusion.

## A bounded-ratio chain of widths

Scan dyadic n starting at 16 and within each scale all even
\(n\le j\le6n\). Keep only strict record lows of the interval
width above. Write w for a retained width and q for the least
denominator in that interval. Then
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 wq^2\ge8/65\quad\text{infinitely often}.
\]

Indeed the successive within-scale width ratio is
\(j(j+1)/(2\pi n)^2\) times \(1+O(2^{-n})\), uniformly.
Eventually it is between 1/64 and 1. With g as above,
\(2g(1)<g(6)<2g(6)\), so by Stirling the next scale starts
above the preceding final width and ends below it. Hence consecutive
records w and v eventually satisfy \(1<w/v<64\), including at
the first new record of each scale.

If the chosen least-denominator fractions change, their distance
is at least \(1/(qq')\) and at most \(w+v\), since both intervals
contain gamma. Consequently
\[
 \max(wq^2,v(q')^2)\ge\frac{\sqrt{wv}}{w+v}\ge8/65 .
\]
An irrational limit forces infinitely many changes, whereas a
rational limit bounds q and the score tends to zero. The score
test is not an independent proof of infinitely many changes.
For n=16,32,64 check_width_chain verifies 274 records, 170
changes and 262 scores at or above the threshold, checking each
minimum by the midpoint test as well.
