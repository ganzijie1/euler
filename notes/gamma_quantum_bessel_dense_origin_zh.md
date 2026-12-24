# 原点的高阶零点与第一项权重

对 \(M\ge D\ge 2\) 和实权重取
\[
 K(t)=\sum_{j=1}^M w_j\frac{t^2}{j^2+t^2},\quad
 A=\int_0^\infty |K(t)|\frac{2\,dt}{t(e^{2\pi t}-1)}.
\]
假设 \(K\) 在 0 至少有 \(D\) 阶零点。对 \(D\ge 2\log(2M)\) 有
\[
 A\ge |w_1|\left(\frac{D}{C\log(2M)}\right)^D
\]
其中 \(C\) 是绝对常数。没有系数高度假设。

## 证明

按比例取 \(A=1\)。设 \(P(z)=K(z)\prod_{j\le M}(1+z^2/j^2)\)，这是次数至多 \(2M\) 的实多项式。令 \(R=D/\log(2M)\)。我们证明
\[
 \max_{|z|=R}|P(z)|\le \exp(O(R\log(2M))).
\]

由 \(\prod_{j\ge1}(1+t^2/j^2)=\sinh(\pi t)/(\pi t)\) 与归一化，在任意实区间 \([t,t+1]\) 上有 \(\int_t^{t+1}|P|\le \exp(O(1+|t|))\)。多项式 Markov 导数不等式说明，在区间最大模点一侧至少有长度 \(\gg M^{-2}\) 的子区间达到最大模的一半。因此
\[
 \log^+|P(t)|\le O(\log(2M)+|t|).
\]
对 \(|t|>2M\)，另用 \([0,1]\) 上 \(2M+1\) 个等距点插值，得到 \(\log^+|P(t)|\le O(M\log(2|t|))\)。

对上半平面 \(z=x+iy,\ |z|=R,\ y>0\)，用 Poisson 核对上述边界上界积分。多项式的对数有 Poisson 上界，由逐个线性因子将上半平面根反射到下半平面即得。在 \(|t|\le 2R\) 上贡献为 \(O(R+\log(2M))\)，其余部分用 Poisson 密度 \(\ll R/t^2\)，其中常数项 \(O(\log(2M))\) 对全概率测度积分仍然是同阶。其余贡献为
\[
 O\left(R\int_{2R}^{2M}\frac{dt}{t}
       +RM\int_{2M}^\infty\frac{\log(2t)}{t^2}dt\right)
 =O(R\log(2M)).
\]
下半平面由共轭对称得到同一界，实点用连续性。

现在 \(P(z)/z^D\) 是多项式。由最大模原理与望远镜乘积，
\[
 |w_1|\frac{M+1}{2M}=|P(i)|\le R^{-D}\exp(O(R\log(2M))).
\]
还原归一化即证。

## 对分离构造的后果

[整数权重构造](gamma_quantum_bessel_dense_integral_zh.md)满足 \(M=O(D^2)\)，前 \(D\) 个倒数矩为零，且 \(|w_1|\ge1\)。故
\[
 \log A\ge D\log D-D\log\log D-O(D).
\]
有符号积分恰为固定的 \(b\gamma-a\)。正负部分的积分均至少为 \((A-|b\gamma-a|)/2\)。任意一方单独取绝对值的估计都无法判断二者是否相等。
