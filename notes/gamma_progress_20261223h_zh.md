# 欧拉常数研究进展｜齐次行列式、周期子空间与二次域取迹

尚未证明 \(\gamma\) 无理。接续[分圆共轭的极限](gamma_progress_20261223g_zh.md)。下面是研究推导，尚待独立审阅，未作首创性判断。用 \(\|x\|\) 表示到最近整数的距离。

## 一个无条件的等价判据

取斐波那契数 \(q\) 及 \(Z_q=q^2(2H_{q^4}-H_{q^8})\)，则
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 \min_{1\le d\le q^{1/4}}\|d Z_q\|>q^{-1/2}
 \quad\text{在无穷多个 }q\text{ 上成立}.
\]
[证明](gamma_correlation_square_zh.md)使用相邻连分数的整数基及[齐次多项式行列式](gamma_correlation_determinant_zh.md)，平方分母排除了额外的线性项。计算覆盖 \(2^{32}\le q<2^{1024}\) 内的 1429 个斐波那契数，全部通过。还缺无穷多层的论证。

## 利用 OpenAI 的周期子空间定理

以 [OpenAI 的整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 为前提，取无理实曲线周期域元素 \(x\)，任意固定 \(A,\epsilon>0\)，则充分大的斐波那契数 \(q\) 满足
\[
 \min_{1\le d\le q^A}d\|d q^2x\|>q^{-\epsilon}.
\]
用到[对称幂](gamma_correlation_period_zh.md)及[二次共轭点处的消失阶](gamma_correlation_square_zh.md)。若 \(x\) 有理，固定分母即可使左端为零。不能将无理周期情形直接应用到 \(\gamma\)。另一种[洛朗多项式估计](gamma_correlation_laurent_zh.md)约束了有理假设下 \(F_n^kH_{F_n}\) 的乘积逼近。

前期的[相关极限](gamma_correlation_zh.md)、[二次幂平移](gamma_correlation_shift_zh.md)和[两个对数的取样](gamma_correlation_farey_zh.md)使用了相同的周期估计。

## 二次域取迹

[反对称矩阵](gamma_correlation_skew_zh.md)给出两端展开的相容条件。[二次域取迹](gamma_correlation_trace_zh.md)将其中的二次无理数情形加强到固定正下界，另有[随层数增长的范围](gamma_correlation_trace_height_zh.md)。这部分可独立于周期定理证明。

若 \(\gamma\) 有理，则对奇数 \(n\)，\(q=F_n\)，任意固定 \(A<1024,\ A>0\)，
\[
 \liminf_{n\to\infty,\ n\ {\rm odd}}\min_{1\le d\le q^A}
 d\|d(2H_q-H_{q^2}+L_n/q)\|>0.
\]
这里 \(L_n\) 为卢卡斯数。证明使用[形式连分数](gamma_correlation_hankel_zh.md)和[零点处的分母检验](gamma_correlation_lucas_zh.md)。换为[有理加权和](gamma_correlation_mixture_zh.md)后可取任意固定 \(A>0\)。若该下极限能证明为零，便可排除有理性。当前结果给出的是有理假设的必要条件。
