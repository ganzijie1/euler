# 约成最简分数后的最高阶 Padé 逼近

沿用[单点误差](gamma_orbit_harmonic_single_zh.md)的 \(m,D_*,f\)。对最高阶偶 Padé 对 \(n=2d,\ l=d\) 令
\[
 \frac ab=D_*+\frac{P(m)}{Q(m)},\qquad b>0,\quad (a,b)=1 .
\]
任取固定 \(0<c<2\)。当 \(2\le n\le c\sqrt{m/\log m}\) 时，有
\[
 \log|b\gamma-a|\ge(1-c^2/4-o(1))m.
\]
这个结论对任意非零有理数倍的归一化都相同。

## 调和数分母

固定整数 \(J\ge2\)。对 \(m/J<p<m\) 的素数令 \(j=\lfloor m/p\rfloor\)。当 \(m\) 足够大时 \(p^2>m\)，于是 \(pD_*\) 模 \(p\) 等于
\[
 H_j-\sum_i k_i(H_j-H_{\lfloor j/p_i\rfloor}).
\]
括号皆正，\(\sum k_i\to\infty\)，故对 \(1\le j\le J\) 此量严格负。其分母整除 \(J!\)，绝对值 \(O_J(\log m)\)，模 \(p\) 不为零。由素数定理再令 \(J\to\infty\)，得 \(\log\operatorname{den}(D_*)\ge(1-o(1))m\)。

## 最高阶对的系数

令 \(\nu_i=\int x^i d\mu(x)\)。通过 \(d\) 行 \(d+1\) 列矩阵 \((\nu_{i+j})_{0\le i<d,0\le j\le d}\) 的带符号最大子式构造 \(A(-x)\) 的系数。正定性保证满秩和解的唯一性。令
\[
 L=\operatorname{lcm}(1,\ldots,2n+2)^2 .
\]
由 Bernoulli 数分母公式，矩阵先乘 \(L\) 可使子式成为整数。矩估计给出
\[
 \log |L\nu_{i+j}|\le 2(i+j+1)\log n+O(n+\log\log m).
\]
每个行列式乘积中 \(\sum(i+j)\le d^2\)，故可取整系数 \(Q\) 使
\[
 \log |LQ(m)|\le \tfrac12 n^2\log n+O(n^2+n\log m).
\]
这里 \(LP\) 也为整系数，且 \(Q(m)\ne0\) 因为 \(A(-x)\) 的根全为正。因此 \(\log\operatorname{den}(P(m)/Q(m))\le(c^2/4+o(1))m\)。

## 合并

由分母的整除关系，\(\operatorname{den}(D_*)\) 整除 \(b\operatorname{den}(P(m)/Q(m))\)。又由单点的相对误差下界，
\[
 |\gamma-a/b|\ge e^{-O(n)}(1+m/n)^{-2n-2}=e^{-o(m)}
\]
其中末式表示右边量级。合并即得结论。该估计在 \(c\ge2\) 时无法给出正的线性主项。
