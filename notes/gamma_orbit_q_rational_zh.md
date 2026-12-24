# 高斯截断的既约分母与实误差

沿用[指数精度近似](gamma_orbit_q_exp_zh.md)中的 \(N=2^k,\ D=N/16\) 及 \(a_j\)。令
\[
 T_N=\int_0^\infty e^{-t}(P_N(t)-1)\frac{dt}t
 =\sum_{j=1}^D\frac{a_j}j,\qquad
 Y_k=2((k+2)T_N-(k+1)T_{2N}).
\]
则 \(Y_k<\gamma\) 对充分大 \(k\) 成立，且
\[
 \gamma-Y_k\asymp k a_D/N,\qquad
 v_2(\operatorname{den}Y_k)=(k+1)D+k-4-v_2(k+1).
\]
特别地分母乘误差趋于无穷。

## 精确赋值

由生成函数
\[
 a_j=\sum_{\ell=0}^{\lfloor j/2\rfloor}
 (-1)^\ell\binom{j}{2\ell}(2\ell-1)!!\,N^{-\ell}.
\]
其中 \((-1)!!=1\)。在 \(j=D\) 处末项分子为奇数，故 \(v_2(a_D/D)=-kD/2-(k-4)\)。所有较早项的赋值都严格更大。在下一尺度再应用一次，两个尺度的差距远大于乘上 \(k+1,k+2\) 的影响，得到公式。

## 有向误差

前篇的微分方程给出
\[
 \tfrac12(\gamma+\log(2N))-T_N=
 a_D\int_0^\infty\frac{e^{-s}s^D}{D!}
 (a_{D+1}/a_D-s/N)K_N(s)\,ds ,
\qquad
 K_N(s)=\int_s^\infty e^{-(t^2-s^2)/(2N)}\frac{dt}t .
\]
有 \(K_N(s)\le N/s^2\)。在 \(D/2\le s\le2D\) 时只取 \(s\le t\le s+1\)，得到 \(K_N(s)\gg 1/N\)。权重密度的均值和方差都是 \(D+1\)，故此段质量趋于 1。括号在此段至少 \(3/8\)，负贡献只在 \(s>N/2\) 才可能出现，在该段其绝对值乘核至多为 \(1/s\)。该段的质量趋零，故误差为正且与 \(a_D/N\) 同阶。

递推比值至少 \(1-2j/N\ge7/8\)，进一步至少 \(1-8j/(7N)\)。用 \(\log(1-x)\ge-x/(1-x)\) 得 \(a_D\ge\exp(-D/24)\)，而下一尺度的第 \(2D\) 项至多 \(\exp(-(2D-1)/32)\)。所以后一尺度误差可忽略，得到 \(Y_k\) 的结论。
