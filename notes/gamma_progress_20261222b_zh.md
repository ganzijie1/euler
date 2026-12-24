# 欧拉常数研究进展｜矩、整数约束和素数分块

截至本次记录，尚未证明欧拉–马歇罗尼常数 \(\gamma\) 无理。以下是待独立复核的研究推导，未作首创性判断。前一轮的[一千万位分母下界](gamma_ten_million_bound_zh.md)仍然是有限检验。

## 与 Schanuel 证明思路的联系

[此前的分析](gamma_progress_20261222_zh.md)讨论了 OpenAI 的周期轨道方法。直接移到指数积分，需要解决不规则奇点处的单点关系保持。[Laguerre 绕行](gamma_laguerre_loop_zh.md)给出一个具体障碍。有限阶有对数平移，取极限时[极点留数恰好补偿对数跳跃](gamma_laguerre_jump_zh.md)。下面用有理矩和多处估值研究这种限制。没有使用指数周期轨道保持定理。

## 一个与无理性等价的判据

[有理二次型](gamma_moment_switch_zh.md)在每个阶数给出一个二维有理正定矩阵，矩阵不含 \(\gamma\)。记最短非零整数向量的平方长度为 \(z_n\)，则 \(R_n=z_n^2/\det G_n\) 在有理假设下趋于零，无理时上极限至少为 1。这个判据依赖[最小平方范数的主项](gamma_moment_constant_zh.md)。已核验第 89 阶首次变换方向。用[经过区间认证的连分数前缀](gamma_moment_cf3_zh.md)可保证至少 240023 个不同的唯一最短方向。还缺无穷多次变化的证明。

[取整定理](gamma_moment_projection_zh.md)控制了整数与实数最小平方范数差。[张量约化](gamma_moment_finite_dual_zh.md)显示固定次数下，范数较小的整数多线性形式只读出两个坐标。[第三个独立方向](gamma_moment_jets_zh.md)的范数主项是 \(88(\log n)^{5/2}/(\sqrt{45}\pi^3)\)。这里的张量是实函数空间上的多线性形式。

## 原始正交逼近的分母

[首一三项递推](gamma_moment_blocks_zh.md)构造一族有理数 \(Y_n\)，[误差](gamma_moment_block_error_zh.md)满足 \(\gamma-Y_n\sim4/(\log n)^2\)。[整块插值](gamma_moment_interpolate_zh.md)与[差商论证](gamma_moment_unscaled_zh.md)推出，固定素数 \(p\ge11\)，在 \([N,2N]\) 内除 \(O_p(\log N(\log\log N)^2)\) 个例外外，
\[
 v_p(\operatorname{den}Y_n)
 =\frac{2p-1}{p(p-1)}n+O_p(\log N\log\log N).
\]
[同时使用多个素数](gamma_moment_almost_zh.md)则得到下界 \((\eta/100)n\log n\) 作用于最简分母的对数，例外个数 \(O_\eta(N^\eta)\)，其中 \(0<\eta<1\)。这说明该族的典型单项无法给出趋零的整数线性式。它并未排除所有例外或多项组合。

另有[二项式权重逼近](gamma_derangement_window_zh.md)，其中可能有效的单项参数被限制在 \(k\) 与 \(n\log n\) 同阶的区间，每个 \(n\) 至多 \(O(\log n)\) 个。
