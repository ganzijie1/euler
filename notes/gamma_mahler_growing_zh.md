# 允许单位根阶数随截断层数增长

沿用[奇数阶求和](gamma_mahler_trace_height_zh.md)。固定整数 \(B\ge0\)，令 \(N=2^K\)，取互异的参数对
\[
 3\le q_i\le Q\quad(q_i\text{ 奇}),\qquad 0\le b_i\le B,\qquad
 t_i=2^{b_i}/q_i.
\]
对充分小的 \(c_0>0\)，设 \(3\le Q\le c_0(\log N/\log\log N)^{1/3}\)。形如
\[
 \sum_i w_i(K+b_i)=0,\qquad \prod_iq_i^{w_i}=1,\qquad
 0<\max_i|w_i|\le\exp\!\left(\frac{c_1(\log N)^2}{Q^3\log\log N}\right)
\]
的整数权重，满足
\[
 D\left|\left(\sum_iw_i\right)\gamma-\sum_iw_i H_{\lfloor Nt_i\rfloor}\right|
 \ge \exp(c_2 N/Q^2).
\]
其中 \(D\) 是调和数之和的既约分母。常数均可只依赖 \(B\)，\(c_1\) 充分小。

## 同时逼近中的常数

在[移位矩阵](gamma_mahler_order_zh.md)中取公共尺度 \(2^B\)，因为 \(1/t_i=q_i/2^{b_i}\) 及 \(u_i/t_i\) 的分母均整除 \(2^B\)，其中 \(u_i=1-\{Nt_i\}\)。不同 \(t_i\) 保持互异。取 \(L\ll_B Q^2(d+1)\) 列足以完成[取值满秩证明](gamma_mahler_superpoly_zh.md)，因为分母多项式中的次数之和是 \(O_B(Q^2)\)。

令 \(J=L+d\)。由 Bernoulli 多项式展开，所有 \(e_{im}\) 在 \(1\le m\le J\) 内的共同分母、绝对值至多 \(\exp(O_B(J\log(2QJ)))\)。令 \(y=z/t_i\)，则 \(g_i(z)\) 是 \(1/t_i\) 乘以
\(1/y-e^{-u_i y}/(1-e^{-y})\)。后者在 \(|y|\le1\) 及正半轴一致有界，Taylor 余项可以统一估计为 \(C^{J+1} y^J\) 对 \(y\ge0\) 成立。故 Laplace 展开到 \(J\) 阶的误差为
\[
 \le (C Q)^{J+1}J!N^{-J-1}.
\]
线性方程行数为 \(O_B(Qd)\)，故 Cramer 法则的对数高度代价为 \(O_B(Q^3 d^2\log(2Qd))\)，这里 \(d\ge1\)。

取 \(d=\lfloor\eta\log N/(Q^3\log\log N)\rfloor\)，先使 \(\eta\) 足够小，再取 \(c_0\) 使取整前至少为 2。高度代价至多 \(d\log N/4\)，其余常数可由缩小 \(\eta\) 吸收。于是整数多项式逼近的误差至多 \(N^{-d/2}\)。使 \(c_1\) 充分小后，加权误差小于 \(1/2\)。由满秩及整数非零性得到
\[
 |S\gamma-A|\ge\exp(-O_B(Q^2d\log N)).
\]

## 末端素数

有理数 \(t_i\) 两两至少相隔 \(1/Q^2\)。对非零权重中的最大值 \(t_*\)，区间 \((Nt_*-N/(2Q^2),Nt_*]\) 的每个素数只在最高调和项出现一次。经典素数定理的误差 \(O(x\exp(-c\sqrt{\log x}))\) 在此尺度为 \(o(N/Q^2)\)。故即使扣除整除该权重的素数，仍有 \(\log D\ge (1/2-o(1))N/Q^2\)。两界合并即得命题。
