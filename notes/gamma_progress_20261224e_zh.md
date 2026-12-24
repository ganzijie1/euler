# 移位矩阵的整数矩与同号余项限制

[上一阶段](gamma_progress_20261224d_zh.md)之后，得到[实端振荡估计](gamma_ein_shift_phase_zh.md)、[固定维商](gamma_ein_shift_quotient_zh.md)及[有限分歧时的有限层结论](gamma_ein_shift_finite_zh.md)。这些结论限制了从无限 Kummer 塔直接取固定维表示的做法。

在整数节点上取 \(P(X)=\sum_{x=1}^N u_x X^x\)，要求 \(\sum u_x\log x=0\)，并令 \(P(e^{-t})\) 的 m 次 Taylor 截断 \(F=\sum c_j t^j\) 有整数系数。记 \(B=F(0)\)，\(T=-\sum_{j\ge1}c_j/j\)。则
\[
 T-B\gamma=\int_0^\infty(P(e^{-t})-\mathbf1_{t<1}F(t))\,dt/t.
\]
质量 1 所需节点上限在充分大的 m 时恰为[不超过 m/2+1 的最大素数的平方](gamma_ein_shift_square_zh.md)。[可达步长](gamma_ein_shift_mesh_zh.md)与[精确素数指数](gamma_ein_shift_meshexact_zh.md)说明每个固定有理数充分晚均可成为 T。

[允许任意次数](gamma_ein_shift_density_zh.md)时，若积分非零，可通过整数多项式的两种伸缩差保持矩与对数相消，使被积函数处处同号。代价由[截断点](gamma_ein_shift_cut_zh.md)、[首项整除](gamma_ein_shift_first_zh.md)、[局部联立](gamma_ein_shift_height_zh.md)、[支撑空隙](gamma_ein_shift_gap_zh.md)及[稀疏插值](gamma_ein_shift_cost_zh.md)限制。具体地，B 非零且绝对积分至多 \(e^{-\lambda m}\) 时，
\[
 \min(N,\log(2+\sum|u_x|))\ge m^{5/4-o(1)} .
\]
局部指数由第一类 Stirling 数的 29130 组整数格计算核验。整条推导仍属研究草稿。它留下了通过正负抵消或更大权重获益的可能，尚未排除 \(\gamma\) 为有理数。
