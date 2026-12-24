# 非负下降阶乘权重无法改善逼近误差

设 \(W_j=F_n((t)_j)\)，其中 \(F_n\) 是[两个积分坐标](gamma_ein_integral_high_zh.md)之差 \(A-\gamma B\)。对充分大 \(n\)，有
\[
 W_j\ge(n)_j W_0,\qquad 0\le j\le n .
\]
另一方面 \(0<B((t)_j)\le(n)_j q_n\)。因此对于下降阶乘基底系数非负且不全为零的实多项式 \(T\)，若次数至多 \(n\)，则
\[
 \frac{A(T)}{B(T)}-\gamma\ \ge\ \frac{p_n}{q_n}-\gamma>0 .
\]
特别地，这包括普通幂基底系数非负的多项式，因为第二类 Stirling 数非负。

## 起始两项

用[前文的留数展开](gamma_ein_hp_gap_zh.md)，有
\[
 W_0=U_n=\frac{n!}e\int_0^\infty
 \frac{e^{-t}}{1+t}\left(\frac t{1+t}\right)^n dt-T_n,
 \qquad 0<T_n\le (n+1)^{-2}.
\]
积分乘 \(n!\) 等于 \(q_n G-s_n\)，可直接令 \(y=t/(1+t)\) 并对 \(y^n(1-y)e^{-y/(1-y)}\) 求导后在 \([0,1]\) 积分来核对齐次递推。初值为 \(G,2G-1\)。\(T_n\) 的界由交错级数得到。

记积分本身为 \(I_n\)。它的差 \(I_{n-1}-I_n\) 至少为 \(\exp(-O(\sqrt n))\)，只需把正被积函数限制在 \([\sqrt n,\sqrt n+1]\)。故
\[
 W_1-n W_0=n^2U_{n-1}+1-nU_n
 =\frac{n\,n!}{e}(I_{n-1}-I_n)+O(1)>0 .
\]
且 \(W_0>1\) 对充分大的 \(n\) 成立。

## 递推

由[下降阶乘权重的递推](gamma_ein_integral_height_zh.md)，令 \(D_j=W_{j+1}-(n-j)W_j\)，则
\[
 D_{j+1}=(n-j)D_j+W_{j+1}-(-1)^j j! .
\]
从 \(D_0>0\) 出发，若 \(D_i\ge0\) 至 \(i=j<n\)，则
\(W_{j+1}\ge(n)_{j+1}W_0>(j+1)!\)。故 \(D_{j+1}>0\)。归纳即得结论。

## 约分后的残差

再假定 \(T\) 为整数多项式，次数 \(k\)，普通幂基底高度 \(H\)，且
\[
 \log H+k\log n\le (1/4-\varepsilon)n\log n .
\]
若 \(A(T)/B(T)\) 收敛到 \(\gamma\)，[统一的分母下界](gamma_ein_hp_uniform_zh.md)给出最简分母的对数至少为 \((\varepsilon-o(1))n\log n\)。结合上一节和[论文推论 1](https://arxiv.org/pdf/1010.1420#page=12)，可知约分后的整数线性形式绝对值趋向无穷。若没有收敛假设，对远离 \(\gamma\) 的取值本身已不可能有缩小到零的残差。
