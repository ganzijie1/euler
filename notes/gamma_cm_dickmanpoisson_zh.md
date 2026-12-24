# 从有限矩阵到实端的精确误差

在[调和数共同逼近](gamma_cm_dickmanharmonicjet_zh.md)中取 \(x=-1\)，并将构造多项式改为
\[
 R(X)=\binom Xn^m=\sum_{j=0}^{mn} b_j\binom{X+j}j.
\]
沿用该文的 \(Q,P_0\)，写 \(w=1/z>0\)。定义
\[
 B_l=R(-1-l)=(-1)^{mn}\binom{n+l}n^m,\quad
 \langle f\rangle_w=\frac{\sum_{l\ge0}B_l w^l f(l)/l!}{\sum_{l\ge0} B_l w^l/l!}.
\]
则
\[
 \frac{zP_0(z)}{Q(z)}-e^w E_1(w)
 =e^w\left(\gamma+\log w+
 \left\langle mH_{n+l}-(m+1)H_l\right\rangle_w\right).
\]
特别 \(z\to+\infty\) 时有理函数趋于 \(mH_n\)。

## 展开

令 \(D(w)=\sum b_j(-w)^j/j!\)。由二项式反演
\(e^wD(w)=\sum B_l w^l/l!\)。将 \(zP_0/Q\) 写成 \(N(w)/D(w)\)，由 \(R(0)=0\) 得
\[
 [w^l]N=(-1)^{l+1}\sum_{j>l} b_j(j-l-1)!/j!.
\]
另一方面对 R 的二项式展开求导后取 \(-1-l\)，\(j>l\) 项含一个零因子，\(j\le l\) 项按对数导数计算，得到
\[
 l![w^l]N=-R'(-1-l)-H_l B_l+
 \sum_{j\le l}b_j(-1)^j\binom lj H_{l-j}.
\]
利用 \(\sum H_l w^l/l!=e^w\operatorname{Ein}(w)\)，以及
\(-R'(-1-l)=m(H_{n+l}-H_l)B_l\)，即得公式。

## 随 n 一起放大参数

取 \(w=t/n^m\)，固定 \(t>0\)。权重的绝对值逐项趋于 \(t^l/(l!)^{m+1}\)。因 \(\binom{n+l}n/n^l\le l+1\)，可用 \((l+1)^m t^l/l!\) 支配，调和项减去 \(m\log n\) 后也能用此上界乘 \(O_m(1+H_l)\) 支配。故误差趋于
\[
 \log t+(m+1)\left(\gamma-
 \frac{\sum_{l\ge0}H_l t^l/(l!)^{m+1}}
 {\sum_{l\ge0} t^l/(l!)^{m+1}}\right).
\]
特别当 \(t=1\)，对数抵消后仍含 \((m+1)\gamma\)。此时还需控制两个无限和的比值。
