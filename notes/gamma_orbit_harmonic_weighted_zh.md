# 平方下标上有理修正的显式指数

沿用[平方下标](gamma_orbit_harmonic_square_zh.md)的 \(F(m)=\gamma-D_m\)。任取 \(0<\delta<2-\sqrt3\)，置 \(H=\lfloor X^\delta\rfloor\)。存在 \(c,C>0\)，使充分大的 \(X\) 上除 \(O(H)\) 个整数以外，每个 \(m\in[X,2X]\) 满足
\[
 |\gamma-D_m-u/v|\ge X^{-CH}\qquad(1\le v\le X^{cH},\ u\in\mathbb Z).
\]

## 按次数选择盒边长

固定 \(\lambda>1+\sqrt3\) 使 \(\delta(\lambda+1)<1\)，取 \(N=\lfloor\lambda H\rfloor\)。在 \(Q=\sum_{i=0}^N q_iT^i\) 上取整数盒 \(0\le q_i\le H^{N-i}\)。记录 \(Q\widehat F\) 的前 \(H\) 个负次系数。用 \(L=\operatorname{lcm}(1,\ldots,N+H+2)^2\) 同时清分母。因 \(|[T^{-j}]\widehat F|\le j!\exp(O(j))\)，第 \(l\) 个记录量清分母后至多有 \(H^{N+l}e^{O(H)}\) 个取值。取最大纤维内各点减去一个固定点，得到短解集 \(\mathcal S\)，有
\[
 \log|\mathcal S|\ge
 \left(\frac{\lambda^2}{2}-\lambda-\frac12+o(1)\right)H^2\log H .
\]

## 排除所有行成比例

写 \(P(Q)=[Q\widehat F]_{\ge0}\)。若所有行 \((Q,P(Q))\) 在 \(\mathbb Q(T)\) 上成比例，则它们均为同一互素对 \((U,V)\) 的多项式倍数。记 \(r=\deg U\)，最大乘子次数为 \(t\)。有 \(r+t\le N\)，且
\[
 H+1+t\le\operatorname{ord}_{1/T}(U\widehat F-V)\le r+O(\log(N+2))
\]
由平方下标的一次消失阶界得到。乘子由 \(Q\) 在 \(r,\ldots,r+t\) 次的系数唯一决定。故
\[
 \log|\mathcal S|\le
 \left(t(N-r)-t^2/2+o(H^2)\right)\log H
 \le \left(\frac{(\lambda-1)^2}{6}+o(1)\right)H^2\log H .
\]
最后用了 \(r\ge H+t-O(\log H)\)。当 \(\lambda>1+\sqrt3\) 时与下界矛盾。故可选两行行列式非零，次数至多 \(2N\)。

## 代入

对 \(m\ge X\)，逐单项式用有限 Binet 展开，保留至乘积的第 \(H\) 个负次项。对 \(h_0(T^2)\) 每隔四次出现一项，对 \(h_0(T)\) 每隔两次出现一项。以首个舍去项估计，得
\[
 |L(Q(m)F(m)-P(Q)(m))|\le X^{-H}H^{N+H}e^{O(H)}
 \le X^{-2cH}
\]
其中 \(c\) 取足够小。清分母后 \(|LQ(m)|\le X^{O(H)}\)。除行列式零点外，至少一行的 \(L(uQ(m)-vP(Q)(m))\) 为非零整数，故有结论。

这里控制的是修正项 \(u/v\)。若 \(\gamma\) 有理，\(F(m)\) 的对数分母为 \((1+o(1))m^2\)，仍远大于 \(cH\log X\)。

## 相邻幂次

固定整数 \(a\ge1\)，令
\[
 F_a(T)=(a+1)h_0(T^a)-a h_0(T^{a+1}).
\]
它在正整数点的对数项也相消。对
\[
 0<\delta<\min(1,a(2-\sqrt3))
\]
同一结论成立。事实上在大于 \(a+1\) 的素数处，导数近似的留数在 \(T=1\) 仍为 \(-(a+1)+a=-1\)，故一次消失阶界不变。现在第 \(j\) 项系数的绝对值至多为 \(e^{O_a(j)}j^{j/a}\)，盒边长可换为 \(\lfloor H^{(N-i)/a}\rfloor\)。两处取对数的计数主项均除以 \(a\)，而余项变成 \(X^{-H}H^{(N+H)/a}e^{O_a(H)}\)。故所需条件为 \(\delta(\lambda+1)<a\)。

当 \(a\ge4\) 时，还可取 \(H=\lfloor X/g(X)\rfloor\)，其中 \(g(X)\to\infty\) 且 \(\log g(X)=o(\log X)\)。此时例外比例为 \(O(1/g(X))\)。然而若 \(\gamma\) 有理，\(F_a(m)\) 的对数分母为 \((1+o(1))m^{a+1}\)。按最大下标衡量，这组指数中 \(a=3\) 给出的极限比值为 \(3(2-\sqrt3)/4\)，略高于 \(a=4\) 的 \(1/5\)。
