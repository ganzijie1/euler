# 完整分圆权重的导子和振幅

设 \(n\) 充分大，\(D=\operatorname{lcm}(1,\ldots,2n)\)，\(B\) 为 \(D\) 的正倍数。沿用[分圆权重](gamma_fredholm_centered_weight_zh.md)中 \(P_n(B)\) 的 \(W\)。则 \(W\) 的最小模数为 \(B\)。更定量地，对每个 \(p\mid B\)，存在单位 \(u\equiv1\bmod B/p\)，满足
\[
 |W(1)-W(u)|\ge B/6.
\]

## 两个相反方向

先假设 \(B/p>n\)。可取 \(1\le k<p\) 使 \(u_\pm=1\pm kB/p\) 都是模 \(B\) 单位。若 \(p^2\mid B\) 任意 \(k\) 均可，否则 \(p\ge5\) 且至多两个禁值。因为 \(j/B<1/p\)，
\[
 2W(1)-W(u_+)-W(u_-)=2B\sum_{1\le j\le n,\ p\nmid j}w_j .
\]
权重 \(w_j\) 符号交替且绝对值递减。故 \(\sum w_j\ge w_1-|w_2|\ge1/2\)。若 \(p\) 为奇素数，\(\sum_{p\mid j} w_j\) 仍交替，其绝对值至多 \(1/p\)。若 \(p=2\)，所剩奇数项均为正，首项已经大于 \(1/2\)。以上给出下界。

若 \(B/p\le n\)，则 \(p>2n\)（否则 \(B/p\ge D/(2n)>n\)），但此时 \(D\mid B/p\)，仍矛盾。因此第一种情形覆盖全部素因子。每个降一级的模数都无法承载权重，最小模数结论由中国剩余定理得到。

## 对表示复杂度的条件性推论

假设[有理点 Gamma 单项式的权重判据](gamma_fredholm_weight_zh.md)所列预印本结论。若
\[
 P_n(B)=C\prod_i\Gamma(x_i)^{c_i},\qquad
 C\in\overline{\mathbb Q(\pi)}^\times,\quad x_i\in\mathbb Q_{>0},\quad c_i\in\mathbb Q ,
\]
则每个 \(p^h\Vert B\) 都满足
\[
 \sum_{p^h\mid\operatorname{den}(x_i)}|c_i|\ \ge\ B/6 .
\]
因为上述 \(u\) 可提升成只改动 \(p\) 分量的分圆作用，并在 \(p^{h-1}\) 上恒等。其余参数的小数部分不变，每项变化绝对值至多 1。用权重差相同即得结论。

因此[对称乘积的实端逼近](gamma_fredholm_centered_zh.md)在 \(B=D\) 时，即使允许改变整个 Gamma 单项式表示，指数绝对值之和仍至少为 \(\exp(2n+o(n))\)。这限制了通过同值重写来降低逼近代价的做法。权重振幅计算本身不依赖预印本。

## 总代价的对数因子

在同一假设下记所有表示的 \(\sum_i|c_i|\) 的下确界为 \(M\)。则
\[
 (1/2+o(1))B\log n\le M\le(3/4+o(1))B\log n.
\]
先记 \(r_j=j|w_j|\)。由 \(r_j=\prod_{i=0}^{j-1}(n-i)/(n+i+1)\)，有 \(1-r_j\le j^2/n\) 以及 \(r_j\le\exp(-j^2/(2n))\)。因此 \(\sum |w_j|=\tfrac12\log n+O(1)\)，只取奇数的和为 \(\tfrac14\log n+O(1)\)，只取 \(j\equiv2\bmod4\) 的和为 \(\tfrac18\log n+O(1)\)。各式可在 \(\sqrt n\) 处截断，前段替代误差与后段总量均有界。

取 \(u=1+B/2\)，则 \(W(u)=W(1)-B\sum_{j\ {\rm odd}}w_j\)。由交替级数 \(W(1)=B\sum w_j-1=O(B)\)，且 \(W(-u)=-W(u)\)。比较 \(u,-u\) 的权重差即得下界。

上界用反射公式将原乘积化为 \(\prod_j\Gamma(j/B)^{-2Bw_j}\) 乘上代数数与 \(\pi\) 的幂。对每个奇数 \(j\le n/2\)，用倍乘公式把 \(\Gamma(2j/B)\) 改写为 \(\Gamma(j/B)\Gamma(1/2+j/B)\) 乘允许的常数。由于 \(w_j>0>w_{2j}\) 且 \(w_j>|w_{2j}|\)，每对共节省 \(2B|w_{2j}|\) 的代价。由三组和式即得上界。这一改写不需要预印本结论。
