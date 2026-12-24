# 高斯近似的奇分母

沿用[有理高斯近似](gamma_orbit_q_rational_zh.md)，记 \(T(N,m)=\sum_{j=1}^m a_j(N)/j\)，其中 \(N=2^k,\ D=N/16\)。允许在 \(|i|\le w\) 上取有理系数 \(\alpha_i,\beta_i\)，各自之和为 1，公分母为 \(B\)。记
\[
 Y=2(k+2)\sum_i\alpha_i T(N,D+i)
   -2(k+1)\sum_i\beta_i T(2N,2D+i).
\]
若 \(w\log N+\log B=o(N)\)，则既约分母的奇部满足
\[
 \log\operatorname{den}_{\rm odd}Y=2D+o(N).
\]
这一结论不限制分子的大小或符号。

## 素数层

对每个奇素数 \(p\)，递推 \(a_{j+1}=a_j-(j/N)a_{j-1}\) 在 \(j=p\) 处重新开始。由[双阶乘公式](gamma_orbit_q_rational_zh.md)，\(a_p\equiv1\bmod p\)，因 \(1\le2\ell<p\) 的二项式系数均被 \(p\) 整除。因此 \(a_{p+j}\equiv a_j\bmod p\) 对一切 \(j\ge0\) 成立，两种尺度均适用。若 \(p>\sqrt{2D+w}\)，则
\[
 pT(N,m)\equiv H_{\lfloor m/p\rfloor}\pmod p\quad(m\le 2D+w).
\]
从 \(p\le 2D\) 中删去 \(p\le (2D)^{2/3}\)、整除 \(B\) 的素数及整除两个窗口中任何下标的素数，损失的对数和至多 \(O(N^{2/3}+\log B+(w+1)\log N)\)。剩余素数上所有截断可换成中心下标，故令 \(r=\lfloor2D/p\rfloor\)，则
\[
 pY/2\equiv (k+2) H_{\lfloor r/2\rfloor}-(k+1)H_r\pmod p .
\]
右侧为负，因为 \(H_r\le1+\tfrac13\log(2D)\) 而半段差至少为 \(1/2\)。对每个 \(r\) 清除分母 \(L_r\)，所得非零整数的对数绝对值至多 \(O(r+\log k)\)。所有 \(r\le(2D)^{1/3}\) 合计损失 \(O(N^{2/3})\)。素数定理给出下界。奇分母整除 \(B L_{2D+w}\) 的奇部，给出上界。

## 非负系数

若各系数均非负，则 \(\gamma-Y>0\) 且
\[
 \gamma-Y\ge \exp(-D/24-o(N)).
\]
确实前篇的积分证明对 \(m=D+o(D)\) 一致适用，\(a_m/a_D=\exp(o(N))\) 由逐项比值的常数界得到。后一尺度仍指数更小。故即使二次幂分母被消去，分母乘误差也趋于无穷。
