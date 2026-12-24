# 欧拉常数的贝塞尔表示能否用于无理性证明

本轮得到[双重节点的统一分母下界](gamma_bessel_all_zh.md)。设 \(x=2^k\)，则在全部 \(n\ge3x\) 上，约分分母的对数至少为 \(cx\log x\)，其中 \(c>0\) 与下标无关。该证明依赖[阶乘归一化](gamma_bessel_factorial_zh.md)、[2 进有限阶计算](gamma_bessel_roots_zh.md)和实数估计。下界排除了这族近似中分母乘误差趋零的方案。

目前没有推出 \(\gamma\notin\mathbb Q\)。本文整理推导与可重复的有限计算，未作独创性判断。前一阶段的[百万位整数证书](gamma_million_bound_zh.md)给出有理性假设下 \(q>10^{1000000}\) 的有限下界。

## 比较矩阵缺少的一个常数

[OpenAI 关于单值作用和周期的预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)在 Comparison maps in families 一节分析辅助系统。这里尝试找一个既保留 \(\gamma\) 又适合正则奇点比较的系统。下述推导独立于该预印本的主结论。

- [多尺度贝塞尔方程](gamma_bessel_regular_zh.md)在零点有幺幂单值作用。在无穷远成为正则奇异的有限张量子商上，单值作用的平方为恒等。这两点迫使该复微分模有有理函数水平基。
- [幂次积分变换](gamma_bessel_transform_zh.md)给出了三种斜率下的结果。正则情形中的欧拉常数逐项抵消。加入参数 \(t^v\) 后，导数给出
\[
 \int_0^\infty e^{-t}K_0(t)\log t\,dt=\log2-2-\gamma .
\]
乘子 \(\Gamma(1+v)\) 承载了这里的 \(-\gamma\)。把整个积分乘 \(e^{cv}\) 会使上式增加 \(c\)，同时保持关于贝塞尔尺度的齐次微分方程及[张量相容关系](gamma_laplace_tensor_zh.md)。因此必须另行利用积分的算术归一化。

## 两条具体的算术条件

[正算子变分](gamma_bessel_green_zh.md)给出 \(L_n(z)\)，逼近
\(R(y^2)=\gamma+\log y+K_0(2y)/I_0(2y)\)。
在 \(y=1\) 处，[固定参数渐近](gamma_bessel_fixed_zh.md)与[整数同余](gamma_bessel_periodic_zh.md)表明，若 \(\gamma=a/b\)，则
\[
 Y_n=\operatorname{nint}(2bD_n(1)(K_0(2)/I_0(2)-2H_n))
\]
对充分大 \(i>j\) 必有 \(Y_i\equiv Y_j\bmod\operatorname{lcm}(i-j,i+j+1)\)。[整数线性关系](gamma_bessel_rigidity_zh.md)对满足类似同余的舍入序列给出唯一性。其统一小误差条件需要从第零项起成立，尾部条件不足以直接使用该结论。

另一条路线取 \(x=2^k\)，令 \(Q_{n,k}=(k+1)L_n(x^2)-k L_n(4x^2)\)。由[正积分及两尺度比较](gamma_bessel_beta_zh.md)，在 \(n\ge3x\) 有
\[
 Q_{n,k}-\gamma\sim(k+1)\pi e^{-4x}.
\]
若无穷多个 \(k\) 有某个这样的 \(n\) 使约分分母 \(q_{n,k}\le e^{4x}/k^2\)，则 \(\gamma\) 无理。因为若 \(\gamma=a/b\)，正整数 \(bq_{n,k}(Q_{n,k}-\gamma)\) 会趋零。对每个充分大的 \(k\)，即使用更宽的门槛 \(e^{4.7x}\) 也至多有一个这样的下标。后续的统一分母下界排除了充分大时的全部例外。

## 计算核对

- [有限和公式](gamma_bessel_sum_zh.md)和[同余核对](check_gamma_bessel_period.py)覆盖原矩阵前 15 阶及全部 \(0\le j<i\le100\)。
- [整数证书](check_gamma_bessel_dual.py)验证 20 个独立整数行，其中 17 个行的绝对值之和小于两倍公共尺度。
- [双参数检查](check_gamma_bessel_beta.py)用三个参数的前八阶原矩阵核对有限和。对 \(k=1,\ldots,6\)，每个 \(k\) 检查从 \(3x\) 起六个下标，约分分母的最小二进制位数依次为 120、343、882、2158、5083、11741。全部超过 \(2^{7x}\) 所需的位数。样本不提供渐近分母估计。
## 后续进展

[尾部同余的有限生成](gamma_bessel_group_zh.md)使用消去递推与牛顿差分。[五阶递推](gamma_bessel_five_zh.md)由[矩阵恒等式](verify_gamma_bessel_five.py)证明。[模素数插值](gamma_bessel_four_zh.md)和[十阶消去](gamma_bessel_three_zh.md)把带反射同余的秩上界降至三，[系数核验](verify_gamma_bessel_residual.py)用有理函数运算完成。

[显式整数基](gamma_bessel_basis_zh.md)确定了秩与趋零误差时的精确格，并给出 \(1,I_0(2),I_1(2)\) 有理线性无关的直接证明，附[初值计算](verify_gamma_bessel_basis.py)。[三次衰减](gamma_bessel_cubic_zh.md)排除两个额外方向。[无同余舍入](gamma_bessel_round_zh.md)给出 \(\|yD_n\|=o(n^{-7})\) 当且仅当 \(y\in\mathbb Z\)。均未证明欧拉常数无理。
[素数 41 分块](gamma_bessel_41_zh.md)结合[精确核验](verify_gamma_bessel_41.py)，进一步给出所有非整数 \(y\) 满足 \(\limsup n^6\|yD_n\|\ge1/69120\)。
[三项奇次修正](gamma_bessel_odd_zh.md)用 \(I_0(1),I_1(1),I_0(2),K_0(1),K_0(2)\) 写出相应的舍入判据，[系数运算](verify_gamma_bessel_odd.py)另附四组高精度核验。
[三系数分离](gamma_bessel_separate_zh.md)算出三个方向的行列式为 \(3/8192\)，推出任意实数 \(y\) 和非零整数 \(r\) 都有 \(\limsup n^6\|D_n(y-4rH_n)\|\ge1/69120\)。

[快速衰减直线](gamma_bessel_line_zh.md)给出五阶解空间与比较问题的联系。[五百万位证书](gamma_five_million_bound_zh.md)由两种计算方法核验。
[快速直线的代数关系](gamma_bessel_algebraic_zh.md)说明即使允许任意有理矩阵把两条线联系起来，也会强迫该矩阵在射影意义下恰为平移 \(T_{2\gamma}\)。
[平移在连续五项上的分母](gamma_bessel_transport_zh.md)用于[有限区间估计](gamma_bessel_block_zh.md)。长度系数 2 对[可变参数](gamma_bessel_block_short_zh.md)有相应的两侧界。[固定无理参数](gamma_bessel_block_fixed_zh.md)的例子使用 Chudnovsky、Fischler 和 Rivoal 的预印本，长度系数可取小于 \(2/3\)。

[双方向判据](gamma_bessel_pair_zh.md)和[最近整数判据](gamma_bessel_nearest_zh.md)进一步简化为[无修正行列式判据](gamma_bessel_nine_zh.md)，附[九行独立性的系数核验](verify_gamma_bessel_nine.py)。

[连续九次及成立频率](gamma_bessel_density_zh.md)证明无理情形下每个固定倍数对应的等式成立集有零上 Banach 密度，并给出有理情形的周期公式。[相邻互素](gamma_bessel_adjacent_zh.md)把非整数情形的命中上密度限制到至多一半，附[矩转移核验](verify_gamma_bessel_adjacent.py)。

[间隔多项式](gamma_bessel_gap_zh.md)给出对 \(b\le 2^{600000}\) 的无条件上密度界 \(1/3000\)，附[四矩传送及五千项核验](verify_gamma_bessel_gap.py)。

[五项坐标中的增长分类](gamma_bessel_growth_zh.md)说明，任意固定混合张量中有多项式增长的代数张量均被全部平移固定。

[移动整数张量](gamma_bessel_moving_zh.md)使用 E 函数线性独立性度量，把这一限制推广到每个固定次数下随下标增长的一段高度范围。

[连续取值的秩限制](gamma_bessel_window_zh.md)把每个充分大下标都有小向量时的必要高度指数提高到 \(1/3\)。

[联合逐次极小值](gamma_bessel_joint_zh.md)给出固定子空间和其余方向的两个精确指数 \(1/3,1/2\)。

[允许分母变化](gamma_bessel_varying_zh.md)用五阶和十阶算子同时检验随下标增长的分母。

[最小阶和次数](gamma_bessel_minimal_zh.md)证明分母序列的有理多项式递推必须至少五阶且系数最高次数至少六。

[四个整数矩](gamma_bessel_moment_zh.md)把检验精度降到 \(n^{-2}\)，正向误差为阶乘衰减。附[八行整数关系证书](verify_gamma_bessel_moment.py)。
[四矩直线的整数距离](gamma_bessel_projection_zh.md)借助 E 函数线性形式估计把单点阈值的指数确定为 \(-1/3\)。[正积分余项](gamma_bessel_offset_zh.md)确定横向距离的首项。[临界分母](gamma_bessel_uniform_zh.md)计算所有无理参数在四矩列上的统一逼近指数。

[直接 Padé 估计](gamma_bessel_pade3_zh.md)使投影格与联合逐次极小值的证明可以独立于预印本，附[行列式核验](verify_gamma_bessel_pade3.py)。

[五个值的 Padé 估计](gamma_bessel_pade5_zh.md)给出含调和数的两个列在内的直接线性形式下界，附[精确插值核验](verify_gamma_bessel_pade5.py)。

[两个 K 值的线性形式](gamma_bessel_K_zh.md)区分无条件的维数下界及有理假设下的逼近限制。

[多尺度独立性](gamma_bessel_multiscale_zh.md)给出显式超越数族 \(E(2^k)-2E(2^{k+1})+E(2^{k+2})\)，其中 \(E(s)=K_0(2s)/I_0(2s)\)。[多尺度级数](gamma_bessel_series_zh.md)给出收敛到 \(\gamma\) 的代数独立截断序列。

[直接截断的分母下界](gamma_bessel_truncate_zh.md)使用八维张量系统与 2 进尾项，适用于全部 \(N\ge3\cdot2^k\)。

[两尾误差的抵消条件](gamma_bessel_tuning_zh.md)限制了固定斜率及对数修正所允许的例外下标。

[多尺度比值与 E 函数值环](gamma_bessel_value_ring_zh.md)考察这些差分在值环上的整性。

[贝塞尔与指数积分的常数像](gamma_bessel_spectrum_zh.md)分析了假设 \(\gamma\) 代数时的零绕数与全绕数约束。

[零绕数常数像的射影分类](gamma_ein_constant_image_zh.md)给出有理函数与多项式两种判据。

[二阶对数矩的非线性例外](gamma_ein_conic_zh.md)把无线性关系时的常值多项式约到至多二次。
[正矩逼近与算术条件](gamma_positive_report_zh.md)汇总 Laguerre 矩阵、指数 8 的谱估计、大素数障碍与变号乘子。
