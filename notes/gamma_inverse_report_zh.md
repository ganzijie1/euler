# 欧拉常数无理性研究进展

目前没有得到无理性证明。下面给出本轮推导及其可检验的局限，均为研究草稿，未作新颖性认定。

## 目前最接近目标的构造

[单位质量与误差方向](gamma_inverse_one_zh.md)同时实现整数权重、权重和 1、对数抵消和头 \(d\) 个倒数矩消失。取 \(N=d^3\)，有
\[
 0<\gamma-\sum_n w_n h_n\le d^{-d}\exp(O(d)).
\]
[整数构造脚本](check_gamma_inverse_one.py)在 \(d=4,6,8,10,12\) 核对全部条件，原始取整结果允许正负方向。[两轮分母修正](gamma_inverse_divisor_zh.md)中 \(d=12\) 的分母从 2268 位减至 51 位，再降至 35 位，最终分母乘误差约 \(0.0003441\)。第二轮允许改变分子。这些检验使用严格区间筛选少数参数，仍缺无穷子列的论证。

## 要证明的估计

取 \(h_n=H_n-1/(2n)\)。对数抵消时，Binet 公式给出
\[
 b\gamma-a=\int_0^\infty K_w(t)\frac{2\,dt}{t(e^{2\pi t}-1)},\qquad
 K_w(t)=\sum_{n\le N}\frac{w_nt^2}{n^2+t^2},\quad
 b=\sum w_n,\quad a=\sum w_nh_n.
\]
这里 \(w_n\) 为整数且 \(\sum w_n\log n=0\)。再要求 \(\sum w_n n^{-2r}=0\) 对 \(1\le r\le s\) 成立，则 \(K_w(t)=O_w(t^{2s+2})\)。如果能构造整数 \(a,b\) 使积分非零并趋于零，就排除了任何固定有理分母。此处需要控制整个积分和非零性。

## 为什么高阶消失还不够

[最小质量](gamma_inverse_mass_zh.md)给出 \(s^{1+\epsilon}\le N\le s^2\) 内最小正 \(b\) 的对数主项 \(2s\log(s^2/N)+O_\epsilon(s)\)。[分层插值](gamma_inverse_unit_zh.md)在 \(N=128(s+1)^2\) 给出 \(b=1\)。[调和值投影](gamma_inverse_free_zh.md)和[高度估计](gamma_inverse_unit_height_zh.md)进一步表明，在这个网格上，令 \(L=\operatorname{lcm}(1,\ldots,N-1)\)，则所有
\[
 (b,a)\in\mathbb Z\times L^{-1}\mathbb Z
\]
都能以 \(\sum|w_i|\le(1+|b|+|a|)\exp(O(s\log s))\) 实现。

例如对每个 \(s\) 都能令 \(b=1,\ a=0\) 或 \(1\)。所得积分分别恒为 \(\gamma\) 或 \(\gamma-1\)，方向相反。又可令 \(b=a=0\) 而权重非零，因为列数超过约束数，且对数约束可按素数分解为有理线性约束。由此可见消失阶本身不能决定符号，甚至不能保证非零。

[逐层修正](gamma_inverse_repair_zh.md)对大奇素数幂提供了带绝对积分估计的显式修正。在允许所有修正时，要求将 \(a\) 调到 \(M^{-1}\mathbb Z\)，其中 \(M\mid L\)，最坏输入所需的最小改变量恰为 \(\lfloor L/(2M)\rfloor/L\)。乘以 \(M\) 后在 \(L/M\to\infty\) 时趋向 \(1/2\)。要消掉这一项，还需针对特定权重的算术信息。

## 与 Schanuel 路线的关系

[采样值分析](gamma_gregory_samples_zh.md)把 Schanuel 命题作为假设时能控制有限组指数样本的超越次数。其中的常数可以任意替换，无法据此识别积分给出的 \(\gamma\)。[整函数伸缩](gamma_ein_scale_general_zh.md)与这里都借鉴高阶消失和整系数约束的思路。这里的有理投影、差分和高度推导不依赖 Schanuel 命题，也没有使用张量算术几何。另一条[方形网格路线](gamma_grid_ladder_zh.md)有带符号的误差主项，尚未证明约分所需的公因数增长。

可复核的脚本包括[插值](check_gamma_inverse_unit.py)、[投影](check_gamma_inverse_free.py)和[逐层修正](check_gamma_inverse_repair.py)。有限计算仅检验公式和若干参数。

## 同号与消失阶

[逐个极点的估计](gamma_inverse_poisson_zh.md)表明，若同号误差小于 \(e^{-cN}\)，第一个非零权重的下标至少为 \(\delta_c N\)。对绝对积分有界的非零整数核，消失的连续倒数偶次矩数至多为 \(O(N/\log N)\)。允许质量为零时有显式整数核达到同一数量级，绝对积分指数小，调和值恰为零。它们的有符号积分也恰为零，不能用来排除有理性。

## 平移差分与取整

[平移差分](gamma_inverse_shift_zh.md)在 \(a=d^3\) 时给出系数 \(b_d=(d!)^2\) 的线性式，误差符号为 \((-1)^{d/2}\)，绝对值为 \(\exp(-(3+\log(2\pi))d+O(\log d))\)。原始调和值分母的对数渐近于 \(d^6\)。[整值多项式修正](gamma_inverse_binomial_zh.md)保留误差主项并把公分母对数降至不超过 \(6.88d+o(d)\)。仍有约 \(2.04d\) 的对数差距。

[临界整除判据](gamma_inverse_critical_zh.md)对选择的整数模数给出有理性的等价条件。[奇偶判据](gamma_inverse_parity_zh.md)只需每个偶数 \(d\) 的 \(O(\log d)\) 次有理数取整。若有无穷多个 \(d\) 各出现至少一个偶数取整值，即可排除有理性。反方向也成立。对 \(d=4,6,8,10,12,14\)，[精确分数计算](check_gamma_inverse_parity.py)分别给出 7、3、7、9、9、10 个偶数值。这里有限次数的出现不能推出无穷性。[平移差分核对](check_gamma_inverse_shift.py)包含精确恒等式与高精度数值测试，[整值多项式核对](check_gamma_inverse_binomial.py)使用精确分数。

## 绝对积分与反射

[局部对照](gamma_inverse_local_zh.md)说明保留每个固定素数处最终的极部，仍可改变奇偶判据所检测的极限。对照例子会放大绝对积分。[一次差分](gamma_inverse_absolute_zh.md)给出了保持绝对积分主项的修正，用[整系数多项式](gamma_inverse_polynomial_zh.md)可把截断阈值降至 \((1+\epsilon)d\log d/0.42\)。[精确分数脚本](check_gamma_inverse_absolute.py)对一次差分检查了 810 层。

对[单个远处差分](gamma_inverse_remote_zh.md)和满足[反射条件的组合](gamma_inverse_hermite_zh.md)，可以从核的绝对积分反推非零调和值分母的下界。[按权重高度估计](gamma_inverse_hermite_height_zh.md)允许任意支撑点数，给出 \(d\log d-d\log\log d-O(d)\) 的对数下界。

## 与奇数点 zeta 值的联系

[Fourier 展开](gamma_inverse_fourier_zh.md)在总权重绝对值至多 \(d^{Cd}\)、绝对积分不超过 1、对数抵消、前 \(d/2\) 个倒数偶次矩为零时，给出了三阶调和值与原误差的关系
\[
 \sum w_n(H_n^{(3)}-1/(2n^3))-b\zeta(3)
 =2\pi^2(b\gamma-A_1)+O(e^{-c_C d/\log d}).
\]
[数值脚本](check_gamma_inverse_fourier.py)对一、三、五阶恒等式共做了九次比较。[高阶分母](gamma_inverse_odd_den_zh.md)证明，若 \(b\ne0\)，末端约 \(d/\log d\) 个奇次调和值的公分母 \(D\) 必须满足
\(\log(|b|D)\ge d\log d-d\log\log d-O_C(d)\)。
这未直接给出一阶调和值的分母控制，也未排除 \(b\gamma=A_1\)。

## 其他估计及复核

[连续伸缩下的公分母](gamma_inverse_logblock_zh.md)用对数积分与部分分式给出下界，[程序](check_gamma_inverse_logblock.py)验证了 2604 个矩。[单个二次幂伸缩](gamma_inverse_dyadic_zh.md)在有理假设下给出必要条件。[末端素数](gamma_inverse_short_zh.md)借助 [Guth–Maynard 推论 1.3、1.4](https://arxiv.org/pdf/2405.20552#page=3)限制大伸缩的分母。

[系数空间的维数](gamma_inverse_shortspace_zh.md)和[单素数投影](gamma_inverse_shortprime_zh.md)给出两个分别可实现的条件。[光滑下标](gamma_inverse_smooth_zh.md)的有向逼近经[分数核对](check_gamma_inverse_smooth.py)。在权重另含 \(i^d\) 因子的情形，[最小质量](gamma_inverse_mass_band_zh.md)与[取整构造](gamma_inverse_band_round_zh.md)给出 \(d\log d+O_\epsilon(d)\) 的质量对数主项。[四组格计算](check_gamma_inverse_band_round.py)检查了辅助列关系。单位质量构造直接在原始权重中取整，去掉这个额外的因子要求。

## 缩小网格后的结果

[二次规模构造](gamma_inverse_quadratic_zh.md)把下标范围缩到 \([(d+1)^2,16(d+1)^2]\)，同时得到单位质量和 \(d^{O(1)}(2\pi e^2)^{-d}\) 的绝对积分上界。调用 [check_gamma_inverse_one.py](check_gamma_inverse_one.py) 中的 \(\texttt{check}(d,(d+1)^2)\) 在偶数 \(4\le d\le20\) 验证了矩、对数、质量与整性。[最小下标计算](gamma_inverse_threshold_zh.md)表明，若只要求头 \(d\) 个倒数矩消失和单位质量，最小上界是
\[
 \max_{q\le d+1}q(d+2-q)
\]
其中 \(q\) 为 1 或素数幂。[整数格程序](check_gamma_inverse_threshold.py)在 \(2\le d\le14\) 核对该公式；加入对数条件后的最小下标依次为 \(6,9,12,16,25,30,30,36,49,56,63,64,81\)。

## 仍需证明的具体命题

[随阶数变化的判据](gamma_inverse_running_zh.md)取三次网格的调和值 \(X_d\) 和 \(L_d=\operatorname{lcm}(1,\ldots,d)\)。只需且必须证明
\[
 \min_{1\le m\le d}\operatorname{dist}(mL_d X_d,\mathbb Z)
 \ge 1/(4d^3)
\]
对无穷多个偶数 \(d\) 成立。[精确检验](check_gamma_inverse_running.py)验证了 \(d=4,6,\ldots,16\) 的七个实例。判据本身适用于其他有同样逼近速度的常数，缺少的是用差分结构强制无穷多次命中。





