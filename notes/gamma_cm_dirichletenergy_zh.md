# 原式趋零所需的最小方差

令 \(Z_p=\sum_{k\le p^{1/8}}c_k(p)A_{p,k}\)，系数有理，和为 1。在 \(Z_p\to0\) 条件下，
\[
 \inf\liminf p\,\operatorname{Var}(\partial_u Z_p)
 =\frac{\pi^2}{3}\left(1+\frac{\gamma^2}{(\log\zeta)''(2)}\right)
 \approx4.5291377176.
\]
采用[协方差公式](gamma_cm_dirichletgram_zh.md)的假设及记号。沿有界的子列，\(\sum d^2 U_d^2=O(1)\)，且 \(U_1=1\)。由[扭曲平均](gamma_cm_dirichletzero_zh.md)的同一估计（对 \(k\le p^{1/8}\) 也成立），
\[
 Z_p=\gamma+\sum_{d\ge2}\Lambda(d)U_d+o(1).
\]
这是因为 \(\log k=\sum_{d\mid k}\Lambda(d)\)，且系数二范数有界。另一方面
\[
 p\operatorname{Var}(\partial_u Z_p)=\frac{\pi^2}3
 \left(1+\sum_{d\ge2}J_2(d)U_d^2\right)+o(1).
\]
由 Cauchy 不等式得下界，其中
\[
 S=\sum_{d\ge2}\frac{\Lambda(d)^2}{J_2(d)}
 =\sum_\ell\frac{\ell^2\log^2\ell}{(\ell^2-1)^2}
 =(\log\zeta)''(2)
\]
由素数幂求和和 Euler 乘积得到。反向在截断范围取 \(U_d=-\gamma\Lambda(d)/(SJ_2(d))\)（\(d\ge2\)），各项取误差至多 \(1/p\) 的有理近似，再作 Möbius 反演。两式中误差仍趋零，给出可达性。

[数值核对](verify_gamma_cm_dirichletgram.py)用有理 Dedekind 和计算余切乘积和，三角因子用 45 位十进制工作精度。对 \(p=1000000000000037,\ K=32\) 协方差主项的最大绝对偏差约 \(1.06\times10^{-10}\)。此处测量的是乘 \(p\) 后的偏差。
