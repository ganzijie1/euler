# 两个独立尺度上可用分母的比例

用[三尺度估计](gamma_quantum_bessel_dense_far_cost_zh.md)的支撑、矩、总变差和绝对积分假设，令 \(c_0>0\) 为该文实轴估计的常数。只要求 \(QA_2,QA_3\) 都是整数。设 \(Q_0\le d^F\) 为指定的正整数，\(F\) 为常数。从 \([d^2,2d^2]\) 的素数中选 \(k\) 个，构成
\[
 Q_S=Q_0\prod_{p\in S}p,
\qquad k=\left\lfloor\frac{Bd\log d+(c_0/2)d-\log Q_0}{\log(2d^2)}\right\rfloor.
\]
即使每个集合可用不同的权重，能使两尺度条件同时成立的集合比例也至多为 \(\exp(-c_1d)\)，其中 \(c_1>0\)。不要求 \(\gamma\) 有理。

## 一个初等对数下界

记 \(\alpha=\log(3/2)\)。对所有整数 \(u,v,\ v>0\) 有 \(|\alpha-u/v|\gg v^{-C_2}\)，其中 \(C_2\) 为绝对常数。为自足起见，取
\[
 I_n=\int_2^3 ((x-2)(3-x)/x)^n\,\frac{dx}{x},\qquad D_n=\operatorname{lcm}(1,\ldots,n).
\]
将 \((5-x-6/x)^n\) 展开，\(x^{-j}\) 的系数被 \(6^j\) 整除，故 \(D_n I_n=a_n\alpha+b_n\)，其中 \(a_n,b_n\) 为整数，\(0<a_n\le D_n12^n\)。常数项的各个贡献均为正。由素数定理 \(D_n\le4^n\) 对充分大的 \(n\) 成立。积分核中的底数至多 \(1/8\)，在 \([9/4,11/4]\) 至少为 \(1/48\)。于是
\[
 48^{-n}/6\le D_n I_n\le 2^{-n}.
\]
取 \(n=\lceil\log_2(4v)\rceil+n_0\)，其中 \(n_0\) 为足够大的绝对常数。若 \(a_nu/v+b_n\ne0\)，其绝对值至少为 \(1/v\)，与上界比较即可。若它为零，用下界除以 \(a_n\) 即可。

## 计数

对每个可行的 \(S\)，把 \(A_3-A_2\) 写成既约 \(u_S/v_S\)。由实轴估计
\[
 |\alpha-u_S/v_S|\le 2d^{-Bd}e^{-c_0d},\qquad v_S\mid Q_S.
\]
故 \(v_S\ge\exp(\Omega(d\log d))\)。因为 \(Q_0\) 只有多项式大小，至少 \(\eta k\) 个来自 \(S\) 的素数整除 \(v_S\)，\(\eta>0\) 为固定常数，以下可排除 \(Q_0\) 的素因子。

取 \(l=\lfloor c_0d/(4\log(2d^2))\rfloor\)。从上述素数中删除任意 \(l\) 个，保留 \(k-l\) 元子集。一个保留集合只能来自一个可行的 \(S\)。事实上若另一个 \(S'\) 也给出同一集合，则
\[
 \operatorname{lcm}(Q_S,Q_{S'})\le d^{Bd}e^{3c_0d/4}.
\]
两个近似的差乘此公倍数是绝对值小于 1 的整数，故近似相等。删掉的每个素数都必须仍在 \(S'\) 内，因而 \(S=S'\)。

设素数池大小为 \(n\asymp d^2/\log d\)，可行集合数为 \(G\)。于是
\[
 \frac{G}{\binom nk}\le
 \frac{\binom n{k-l}}{\binom nk\binom{\lfloor\eta k\rfloor}l}
 \le\left(\frac{k}{n-k}\right)^l\le e^{-c_1 d}.
\]
这证明绝大多数上述分母不能满足要求。计数尚未排除一条特殊的可行子列。
