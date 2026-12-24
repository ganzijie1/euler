# 三阶级数路线的结论和缺口

尚未证明欧拉常数 \(\gamma\) 无理。以下结论是工作区的研究推导，未经独立审稿，未认定首创性。

## 可以逐项检查的判据

记
\[
 H_j=\sum_{i=1}^j1/i,\quad
 R(x)=\frac{\sum_{j=0}^{4x} H_jx^{3j}/(j!)^3}{\sum_{j=0}^{4x}x^{3j}/(j!)^3}.
\]
取 \(x=2^\ell\)，令 \(C(x)=(\ell+1)R(x)-\ell R(2x)\)。无理性等价于下式在无穷多个这样的 \(x\) 成立
\[
 \min_{a\in\mathbb Z,\ 1\le b\le2^{6x}} |C(x)-a/b|<2^{-7x}.
\]
原因是 \(|C(x)-\gamma|=2^{-(6.492\ldots+o(1))x}\)。[完整推导与有限检验](gamma_cubic_bessel_farey_zh.md)中 \(x=4,8,\ldots,1024\) 九次均成立。尚未得到独立的无穷多次命中论证。

## 为什么直接清分母无效

1. [三阶积分](gamma_cubic_bessel_zh.md)和工作区已有的[Mellin 分析](gamma_ein_hp_tensor_mellin_zh.md)将误差写为指数项乘以正弦加低阶修正。
2. [二进相位分析](gamma_cubic_bessel_phase_zh.md)使用 OpenAI 的曲线周期子空间定理防止正弦在二幂上异常接近零。此处用到的是 \(\pi\) 属于曲线周期域，无需假设 \(\gamma\) 属于该域。
3. [多组齐次变量](gamma_cubic_bessel_multigraded_zh.md)采用分级 Padé 构造和[函数的微分 Galois 群](gamma_ein_hp_tensor_sl3_zh.md)推得
\[
 \log\operatorname{den} C(x)\ge(6-o(1))x\log x .
\]
因此清分母后的绝对误差趋于无穷。分母下界适用于任意整数尺度上的固定多组伸缩，只要整数系数对数高度为 \(O(x)\)，且系数和非零。相位下界目前使用固定有限素数集合。

## 已经分析的两种修改

* [移位后的间隔下界](gamma_cubic_bessel_gaps_zh.md)及[固定公共分母的构造](gamma_cubic_bessel_lcm_zh.md)说明，在所述大小条件下，想让一个比值的高度只有指数大，至少需要改动 \(\gg\log x\) 个位置。对分母适合的给定目标，\(O(\log x)\) 个位置就足够。
* 对同一个整值多项式加权的导数修正比值，如果要求它的高度至多指数大，并排除纯端点项，[分级下界](gamma_cubic_bessel_graded_zh.md)给出次数至少 \((4-o(1))x\)。[反向构造](gamma_cubic_bessel_graded_sharp_zh.md)在次数 \(4x+4\) 允许所有节点权重严格为正，并能实现任意指定的指数高度有理数。

上述反向构造都要求预先知道目标有理数。要用于无理性证明，需另找能自动满足实误差界和算术高度界的选取方法。
