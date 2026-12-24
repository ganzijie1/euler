# 欧拉常数研究进展｜周期子空间定理和调和数的同时逼近

尚未证明 \(\gamma\) 无理。本轮从[整数对数消元](gamma_progress_20261223d_zh.md)转向有限高度的 Kummer 端点与相邻调和数。下述推导未经独立审稿。

## 利用 OpenAI 方法得到的限制

使用 [OpenAI 的 Lean 整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)，在实数端对多次幂同时作三角变换，在有限素数处抵消这些幂的高度。以该定理为前提，设 \(M=2^m\)，则对任何正的无理实曲线周期域元素 \(x\) 及固定 \(s>1\)，[端点逼近](gamma_kummer_allpowers_zh.md)满足
\[
 E_M(s,x)=\min_{1\le u,v\le M^s}|M\log(u/v)-x|=M^{1-2s+o(1)}.
\]
若 \(x\) 有理，非整数 \(s>1\) 下[指数为阶梯函数](gamma_kummer_pade_zh.md)。这两种结论尚未确定 \(\gamma\) 所处的情形。相关的[临界高度](gamma_kummer_fixedheight_zh.md)及[全整数尺度](gamma_kummer_interval_zh.md)给出不同的极限规律。

对 \(H_M\) 的[单层估计](gamma_kummer_harmonic_zh.md)需要 \(\gamma\) 属于曲线周期域。另由[多层组合](gamma_kummer_triangle_zh.md)，无需这一假设，固定任意 \(A,\delta>0,\ \xi\in\mathbb R\)，前 \(X\) 层满足
\[
 \exists d\in[1,2^{Am}]\cap\mathbb Z,\qquad d\|d(H_{2^m}+\xi)\|\le2^{-\delta m}
\]
的层数为 \(O_{A,\delta}(\log X)\)。对任意平移的一致上界量级最佳。这里仅需外部定理给出的 \(\log2\) 无理性指数 2。

## 可以直接核对的判据

[二次幂判据](gamma_kummer_dyadic_zh.md)本身不依赖外部子空间定理。\(\gamma\) 无理等价于无穷多个 \(M=2^m\) 有 \(M^2 E_M(3/2,\gamma)>1/10\)。[球算术](../check_gamma_kummer_pade.py)在 249 层中检出 232 层满足该式。

[相邻调和数判据](gamma_kummer_joint_zh.md)用两个底数的同时逼近，允许使用外部子空间定理。[整数格](../check_gamma_kummer_joint.py)验证 167 层。[整数倍参数](gamma_kummer_average_zh.md)将分离阈值提高到平方根尺度。两个计算都需要独立的无穷多层论证。

## 其他估计

[阶乘截断分母](gamma_factorial_rare_zh.md)、[窗口系数](gamma_factorial_window_zh.md)、[单位分数](gamma_factorial_egypt_zh.md)和[高阶差分](gamma_factorial_smooth_zh.md)处理了系数增长及素因子限制。[固定有限多个局部条件](gamma_factorial_local_zh.md)下可同时逼近任意实数，说明只增加这些条件仍无法排除有理目标。
