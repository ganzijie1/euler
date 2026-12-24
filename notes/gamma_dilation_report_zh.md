# 欧拉常数的伸缩判据与有限算术证书

**目前没有证明欧拉常数无理。** 这份研究笔记的核心是一个用有理数计算的二维二次型。它的两个极小值分别衡量第一条短整数向量和与它线性独立的第二条短整数向量。固定阶下，第二个极小值的极限区分欧拉常数的有理性。尚缺能迫使第二个极小值趋零的算术估计。

## 可以独立核对的有限结果

取 \(r=64,\ N=24,\ M=96\)。由[有理数核验](verify_gamma_dilation_64.py)得到
\[
 \begin{aligned}
 |63927682588921527755566\,\gamma-36900059811178485243659|&<3\cdot10^{-23},\\
 |64087534716916141042081\,\gamma-36992328963524820886483|&<3\cdot10^{-23}.
 \end{aligned}
\]
这两个整数对的行列式绝对值为 1。若 \(\gamma=p/q\) 既约，则至少一个误差不小于 \(1/q\)，所以 \(q>10^{23}/3\)。[仅用标准库的另一项复核](verify_gamma_rational_test.py)使用[有理级数界](gamma_dilation_rational_test_zh.md)得到更精确的方向
\[
 \frac{36992328963524820886483}{64087534716916141042081}
 <\gamma<
 \frac{36900059811178485243659}{63927682588921527755566}.
\]
两端的分子分母组成行列式绝对值为 1 的矩阵。夹在中间的既约有理数对应两个向量的严格正整数线性组合，故必有 \(q\ge128015217305837668797647\)。这个有限界用于检验方法，未作纪录或首创性判断。

## 二次型怎样算

令 \(w_n\in\mathbb Q\)，取 \(N\le n\le M\)。对数条件来自[同时伸缩插值](gamma_common_dilation_zh.md)和[正整数取样](gamma_integer_dilation_zh.md)。令
\[
 P_r(X)=\sum_{j=1}^r(1-X)^{j-1}/j,\qquad
 Z(X)=\sum_n w_n X^{n-N}.
\]
令 \(c_j=[X^j]X^NP_r(X)Z(X)\)。要求 \(\sum_j c_jv_p(j)=0\) 对每个 \(p\le M+r-1\) 的素数成立，并令
\[
 S=\sum w_n,\qquad A=\sum w_n H_{n-1}.
\]
仅要求 \(S,A\) 为整数。对每一对取满足上述条件的 \(Z\) 的最小平方积分
\[
 Q_M(S,A)=\min\int_0^1 Z(x)^2x^{N-1}(1-x)^{r-1}\,dx.
\]
[计算程序](check_gamma_dilation_quotient.py)以有理 Beta 矩构造 Gram 矩阵 \(G\)。保留 \(S,A\) 及独立的素数约束作为矩阵 \(C\) 的各行，令 \(J\) 表示在两坐标之后补零，则矩阵为 \(J^t(CG^{-1}C^t)^{-1}J\)。再做二元二次型约化。有限样本的误差由[正核公式](gamma_dilation_density_zh.md)和 Cauchy 不等式直接得到
\[
 |S\gamma-A|^2\le Q_M(S,A)\frac{\mathrm B(N-2,r)}{(r+1)^2}.
\]
核验中没有调用 \(\gamma\) 的数值。

## 一般估计的依赖关系

固定 \(r\ge1,\ N\ge3\)。[完全加性函数的伸缩刚性](gamma_dilation_limit_zh.md)证明对充分大 \(M\) 有满秩，且
\[
 Q_M(S,A)\longrightarrow (S\gamma-A)^2/\|h_r\|^2 .
\]
先由[两种伸缩的对偶估计](gamma_dilation_rate_zh.md)把问题化为有限个单项式矩，再由[Jacobi 多项式外推](gamma_dilation_extrapolation_zh.md)与[端点下界](gamma_dilation_sharp_zh.md)得到
\[
 \sqrt{Q_M(S,A)}\asymp_{r,N}|S\gamma-A|+|S|M^{-r}\log M.
\]
这些是推导草稿，未做独立审稿或形式化验证。常数依赖 \(r,N\)，因此固定 \(M\) 增大 \(r\) 的有限样本不能代入这一渐近式。

若要求所有 \(w_n\) 均为整数，则另有[单位根处的整除](gamma_dilation_primes_zh.md)和[端点限制](gamma_dilation_endpoint_zh.md)。若走费马曲线的张量特征路线，[公共核上的局部分离](gamma_torsion_kernel_zh.md)与[Beta 对照](gamma_beta_tag_zh.md)说明了需要额外的复数下界。上述有理二次型推导独立于这些局部结果。

## 整数投影与高度

[有限区间的证明](gamma_dilation_quadratic_zh.md)和[调和数投影修正](gamma_dilation_both_zh.md)给出整数权重实现任意两个整数投影的支撑上界 \(O(r(N+r))\)。当 \(N=O(r)\) 时，[素数下界](gamma_dilation_threshold_zh.md)给出平方量级的必要性。[整数权重闭包](gamma_dilation_integral_closure_zh.md)另用两种 Mahler 方程讨论固定阶的无限支撑极限。

若允许调和数与对数使用两组权重，只在 1 处匹配 Taylor 系数，则[联合取整](gamma_dilation_joint_rounding_zh.md)可控制整数解高度。其上界含有 \(|S\gamma-A|\)，仍需独立的非零性及逼近论证。

## 正部分和与整数取整

一级取样有[整数范数估计](gamma_dilation_integer_rate_zh.md)和[取整测试](verify_gamma_integer_rate.py)。若改用梯形公式并要求权重的部分和非负，则[分层分母修正](gamma_forest_prime_zh.md)和[最小支撑估计](gamma_forest_optimal_zh.md)给出一个[有限整数判据](gamma_forest_criterion_zh.md)。已核验十组，但尚未推出无穷多组。
