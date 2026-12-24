# 任意高阶消去仍可漏掉一个单位

沿用[两点差分](gamma_cm_kubertslope_zh.md)中的条件性导子 \(D\)。以下实分析恒等式无条件，导数值使用[相对 Schanuel 预印本定理 9.2 的假设](https://hexagonmath.org/pdf/2612.01535v1#page=25)。

每个整数 \(m\ge2\) 都有整数多项式 \(P(X)=\sum_{j=0}^d c_jX^j\)，满足
\[
 c_0=1,\quad d=O(m^2\log(m+1)),\quad
 \sum |c_j|\le(d+1)^2,\quad P\ge0\text{ 在实轴上},\quad (1-X)^m\mid P .
\]
事实上将 \(\{0,\ldots,L\}\) 的子集按前 \(m\) 个幂和（从零阶开始）分类。类别数至多 \(\prod_{i=0}^{m-1}(1+(L+1)^{i+1})<2^{L+1}\)，只需 \(L=\lceil C m^2\log(m+1)\rceil\) 且常数充分大。两个不同的同类子集给出系数为 \(0,\pm1\) 的非零差多项式。除去最低次单项式因子再平方即可。

取 \(h=1/(4d),\ x_j=1+(j-1/2)h\)。令
\[
 b_n=-\sum_j c_j\log(n+x_j),\qquad B_N=\sum_{n=N}^\infty b_n,\quad N\ge0 .
\]
每项是大于 1 的有理数的对数。由对数差的积分公式，
\[
 b_n=\int_0^\infty e^{-(n+x_0)t}P(e^{-ht})\,\frac{dt}t>0 .
\]
用 \(e^{-jht}\) 的 \(m-1\) 阶 Taylor 展开消去低次项，余项绝对值至多 \((jht)^m/m!\)，故
\[
 0<b_n\le\frac{(d+1)^2}{m\,4^m(n+x_0)^m}.
\]
由于 \(\sum c_j=\sum c_j x_j=0\)，对有限和用 Gamma 递推并在上端用 Stirling 公式，得到
\[
 B_N=\sum_j c_j\log\Gamma(N+x_j),\qquad
 DB_N=\sum_j c_j(3/2-x_j)-c_0=-1 .
\]
最后一步用 \(x_0<1\)，其余节点都在 \((1,2)\)。所以每项导数为零，尾和导数恒为 \(-1\)。即使让 \(m\) 趋于无穷而保持整数系数总量为多项式级，差异仍存在。每个固定乘积给出幂次衰减，幂次随构造提高。

## 何时可排除这个例子

对于任意正有理节点，若两个低阶矩为零且系数为整数，同一计算给出
\[
 DB_N=\sum_j c_j\left(\lfloor x_j\rfloor-\tfrac12{\bf1}_{x_j\in\mathbb Z}\right).
\]
故限制在同一开单位区间时确实可以交换。但此时一次矩已为零。在 \(R(x)=\log\Gamma(1+x)+\gamma x\) 的任意这种组合中，目标系数也为零。要保留一次矩，必须处理调和级数的减项。
