# 由实数端的改变量控制 Mellin 零点数

[同次项分母估计](gamma_cm_harmonicmellintail_zh.md)中的稀疏条件可以去掉，还可用实数范数代替系数高度。设
\[
 P=2x^a-x^{a^2}+Q(x)-Q(x^2),\quad
 Q=\sum_{i=1}^d c_i x^i(1-x)^{D-i},\qquad
 c_i\in\mathbb Z,\quad a^2\le D,\quad a\to\infty .
\]
记 \(E=1+\|P\|\)。对趋于无穷的整数 b，假定
\[
 D=b^{O(1)},\quad d\log b=o(D),\quad
 \log E=o(\min(D,b^2/\log b)),\quad |Z_b(P)-\gamma|=o(1/b).
\]
则
\[
 \log\operatorname{den}(Z_b(P))\ge(1-o(1))b^2 D.
\]

## 范数传递

记 \(P_0=2x^a-x^{a^2}\) 及 \(R=P-P_0\)。由加权积分定义及 Markov 界，
\(\|R\|_\infty\ll D^2 E,\ \|R'\|_\infty\ll D^4 E\)，这里无下标区间均为 \([0,1]\)。因 R 在两端为零，
\[
 |Q(e^{-t})|\le\sum_{j\ge0}|R(e^{-2^j t})|
 \ll D^4 E\sum_{j\ge0}\min(2^jt,e^{-2^jt})\ll D^4 E.
\]
最后将和在 \(2^jt=1\) 分开。故 \(\|Q'\|_\infty\ll D^6 E\)。记 \(Q=\sum w_i x^i\)，反复用 Markov 界可得 \(|w_i|\ll D^4 E(2D^2)^i\)。由 \(x=y/(1+y)\) 换元得
\[
 c_i=\sum_{j\le i}w_j\binom{D-j}{i-j},\qquad
 \log\max_i|c_i|\le\log E+O(d\log D).
\]

## 零点的代价

令 \(M(z)=\int_0^1 x^{z-1} Q(x)/(1-x)\,dx\)。由于 Q 在两端为零，\(\Re z\ge-1/2\) 时 \(|M(z)|\ll D^6 E\)。有精确公式
\[
 T(F_m Q)=-\frac1m\sum_{l=1}^m M(l/m),
\]
由 \(T(F_m Q)=-\int_0^1 Q(x^m)/(1-x)\,dx\) 换元得到。

另一方面由调和数展开，
\[
 Z_b(P_0)=\gamma+\frac{2/a-1/a^2-2T(P_0)}b+O(b^{-2})
 =\gamma-\frac{2\gamma+o(1)}b .
\]
故 \(|Z_b(R)|\gg1/b\)，并由平均公式得
\(\max_{[0,1]}|M|\gg1/b\)。这也保证 Q 非零。

若 M 在 \([0,1]\) 有 h 个不同零点 \(\alpha_i\)，在圆盘 \(|z-1/2|\le1\) 内除去各零点的 Blaschke 因子。对实数 \(v,w\in[-1/2,1/2]\) 有
\(|(v-w)/(1-vw)|\le4/5\)。由最大模原理，
\[
 1/b\ll D^6 E(4/5)^h,\qquad h=O(\log(bD E)).
\]
在[同次项估计](gamma_cm_harmonicmellintail_zh.md)中取 \(B=2b^2\)，用 h 代替 \(s-1\)。损失总计
\[
 O\big(b^2(\log E+d\log b)+D\log b\,\log(bD E)\big)=o(b^2D).
\]
该素数区间内其他项均为整，得到结论。
