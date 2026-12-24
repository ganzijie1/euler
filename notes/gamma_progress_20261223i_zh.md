# 欧拉常数研究进展｜短区间调和和、伽马值与素数计数

尚未证明 \(\gamma\) 无理。接续[二次域取迹](gamma_progress_20261223h_zh.md)，以下为研究推导，尚需独立复核。

## 有限层证据

[斐波那契检验](gamma_correlation_gap_zh.md)若在无穷多个下标通过，便推出无理性。用[一千万位分母证书](gamma_ten_million_bound_zh.md)，可推出第 10000 至 40000000 层中有[连续通过区间](gamma_correlation_finite_zh.md)。另有[一次无条件的长区间存在性结论](gamma_correlation_terminal_zh.md)，在第 1.4 亿层后存在至少 17.5 万层连续通过的区间。即使 \(\gamma\) 有理，这样的连续区间也会出现。

## 分母的极限

[新增素数](gamma_correlation_fresh_zh.md)和[多区间取样](gamma_correlation_strips_zh.md)能限制固定次数的精确多项式关系。进一步由[分母积分](gamma_correlation_denominator_zh.md)和[起点平均](gamma_interval_average_zh.md)，研究起点为平方量级的短区间。对 \(N^2\le a\le2N^2\)，记
\(D(a,N)=\operatorname{den}(H_{a+N}-H_a)\)，则
\[
 \log D(a,N)=N(\log(a/N)+1+\gamma)+o(N)
\]
一致成立。证明包括[局部直线逼近](gamma_interval_loss_zh.md)对约分损失的逐点估计，以及[倒数相位的素数指数和](gamma_interval_diagonal_zh.md)。[归一化的根式](gamma_interval_radical_zh.md)趋于 \(e^\gamma\)，对数高度趋于 \(\gamma\)，次数为 \(N\)。[多个不同起点](gamma_interval_joint_zh.md)的根式在适当条件下次数相乘。

## 伽马函数和 Schanuel 猜想

在 \(a=N^2+jN\) 的连续 \(m\) 个起点，取 \(D(a,N)/\binom{a+N}N\) 的既约分子。各分子的最大公因数的对数除以 \(N\) 的[极限](gamma_interval_chain_zh.md)为
\[
 L_m=\gamma+m\log\Gamma(1+1/m).
\]
对应全部缺失的极限为 \(K_m=1-\gamma+m\log\Gamma(2-1/m)\)。以 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 为前提，[对称组合](gamma_interval_schanuel_zh.md) \(L_p+K_p\) 对奇素数 \(p\) 连同 \(\pi,\log\pi\) 代数独立。消去伽马函数的 \(L_2-K_2=2\gamma-1\) 仍未确定无理性。

另一组[对称多项式权重](gamma_interval_zeta_zh.md)可以还原全部奇数 ζ 值。[反对称权重](gamma_interval_antisymmetric_zh.md)给出 \(\gamma\) 和负奇数处的 ζ 导数。21 组数值积分吻合。这里用到的独立性结论均不足以证明反对称部分的最低阶项无理。
