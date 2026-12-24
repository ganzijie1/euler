# 欧拉常数研究进展｜调和数余项与有理极限的对照

接续[矩阵特征根](gamma_progress_20261223l_zh.md)。本轮没有证明 \(\gamma\) 无理。以下为待复核的研究推导。

## 与 Schanuel 路线的关系

此前[两点联合推导](gamma_iterated_joint_zh.md)依赖前述预印本中的独立性结果。即使采用这些前提，仍允许 \(\Gamma'(1)+r\Gamma(1)=0\) 成为唯一的代数系数线性关系，其中 \(r\) 可为有理数。本轮尝试用整数行列式排除这一种情形。

## 不依赖预印本的估计

[调和数余项](gamma_harmonic_pade_gap_zh.md)的所有 Hankel 矩阵可逆。[二进组合](gamma_harmonic_dyadic_gap_zh.md)消去对数后得到
\[
 |q((k+1)H_{2^k}-kH_{2^{k+1}}-\gamma)-a|
 \gg_\epsilon 2^{-k}q^{-1-\epsilon}
\]
对 \(1\le q\le\exp(c_\epsilon k^2/\log k)\) 成立。组合的既约分母对数渐近于 \(2^{k+1}\)。

[两组多项式](gamma_harmonic_sparse_gap_zh.md)把范围放宽到 \(\exp(N^\delta)\)，允许区间 \([N,2N]\) 有少量例外。[平方截断](gamma_harmonic_square_gap_zh.md)用模素数反对角矩阵将该方法应用到 \(2H_n-H_{n^2}-\gamma\)。其有理部分的分母对数渐近于 \(n^2\)。

[有理极限对照](gamma_harmonic_rational_model_zh.md)证明只靠这些估计和大素数同余无法确定极限的无理性。保留 \(cn<p\le n\) 上的同余和最小公倍数分母条件时，任意实数偏移能模拟到 \(e^{-cn+o(n)}\) 的精度。若能达到 \(e^{-(c+\eta)n}\)，则偏移必为有理数。

## 另一条路线

[移位迹](gamma_laguerre_trace_shift_zh.md)和[修正递推](gamma_laguerre_trace_correction_zh.md)给出[整数格](gamma_laguerre_trace_three_zh.md)与[最短向量问题](gamma_laguerre_trace_minimum_zh.md)。[两个指数积分](gamma_laguerre_trace_dual_zh.md)给出[增长判据](gamma_laguerre_dual_scale_zh.md)。换成 \(e,e^{-1}\) 作辅助量时，若 \(\gamma\) 有理，两组最短长度均有界。若无理，至少一组上增长指数达到 \(1/9\)。[大部分商](gamma_laguerre_dual_leap_zh.md)和[两层分离](gamma_laguerre_dual_riccati_zh.md)给出相邻尺度的必要条件。仍缺独立的无界性证明。
