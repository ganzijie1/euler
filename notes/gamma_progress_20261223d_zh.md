# 欧拉常数研究进展｜整数对数消元的限制

尚未证明 \(\gamma\) 无理。接续[分圆对数的局部代数独立](gamma_progress_20261223c_zh.md)，本阶段研究如何在实数近似中精确消去整数对数，以得到 \(B-A\gamma\)。以下是研究笔记的推导，尚待独立复核。

## 从余切和到有限对数

[实端有理关系](gamma_cotangent_rational_zh.md)、[角度限制](gamma_cotangent_angle_zh.md)和[原始特征矩阵](gamma_cotangent_vandermonde_zh.md)约束了小角度余切和取样中的消元。[插值分母](gamma_cotangent_denominator_zh.md)和[取整](gamma_cotangent_round_zh.md)处理了局部整性。由[三项关系](gamma_cotangent_threeterm_zh.md)到[中心系数](gamma_cotangent_coefflimit_zh.md)可以逼近 \(\gamma-\log\pi\)。另一方向的[尺度极限](gamma_cotangent_infinite_zh.md)给出 \(\gamma+\log\pi\) 的逼近。

设 \(\eta(s)=(1-2^{1-s})\zeta(s)\)。[有限 Euler 变换](gamma_cotangent_euler_zh.md)同时处理 \(\eta'(0)\) 和负奇数处导数，消去 \(\log\pi\)。对整数值奇多项式 \(P=\sum b_d X^d\)，令 \(A=\sum b_d\eta(-d), B=\sum b_d\eta(-d)H_d\)。目标是在 \(A\ne0\) 时精确消去全部整数对数，控制 \(A,B\) 的分母，并证明清分母后的误差非零且趋于零。[调和数项](gamma_cotangent_bden_zh.md)中的素数分母可能达到上界。

## 截断位置的影响

固定负奇数处截断长度 \(2D\)，其中 \(D\) 是次数上界。零点截断长度 \(H\) 若在 \((1+\delta)D\) 到 \(2D-1\) 之间，[二项式尾和](gamma_cotangent_tailgcd_zh.md)迫使 \(\log|2A|\gg_\delta D^{3/2}/\log D\)。若 \(2A\) 是整数，[最低次数限制](gamma_cotangent_split_zh.md)还覆盖从 \(0.045D\) 到 \(D\) 以及略高的区间。

当 \(H=2D\)，[误差主项](gamma_cotangent_cutoff_zh.md)与 \(3^{-d}\) 同阶。若还要求逐项绝对误差和至多 1，[整数格检验](gamma_cotangent_spacing_zh.md)排除了 \(200\le D\le1000\)。用[素数幂筛选](gamma_cotangent_filter_zh.md)、[三次项比较](gamma_cotangent_cubic_zh.md)及[短有理和](gamma_cotangent_gap_zh.md)，推得充分大的两个可行阶数 \(D<D'\) 满足
\[
 D'/D\in (1.02,1.0554)\ \cup\ (1.17,\infty).
\]
这些限制仍容许稀疏阶数，以及利用带符号误差相消的其他方案。
