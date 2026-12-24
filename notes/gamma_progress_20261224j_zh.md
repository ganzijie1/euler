# 从局部矩阵到中段截断的同时同余

接续[一次矩区间](gamma_progress_20261224i_zh.md)。本阶段没有得到欧拉常数无理性的证明。

## 局部矩阵

[二次型](gamma_gregory_pencil_zh.md)在素数幂阶的归一化模 p 值为 \(1+2Y-Y^2/2\)，有[局部极限](gamma_gregory_pencillimit_zh.md)与[一阶变化公式](gamma_gregory_pencilvariation_zh.md)。[扰动构造](gamma_gregory_pencilmatch_zh.md)说明这些局部数据还容许实端点移动。同时要求[全体扭转检验消失](gamma_gregory_pencilorbit_zh.md)能排除指定扰动，但[固定端点](gamma_gregory_penciltwist_zh.md)不蕴含这些检验。[幂代换](gamma_gregory_power_zh.md)也有[二次项消失](gamma_gregory_powerlimit_zh.md)的特殊情形。

## 实端逼近和整性

[四项组合](gamma_gregory_nearhalf_zh.md)有 \(2^{-N+o(N)}\) 的双侧误差，分母过大。[稠密权重的分母下界](gamma_gregory_denseweights_zh.md)给出非零质量的整性代价。[128 阶证书](gamma_gregory_central_zh.md)给出行列式绝对值 84 的两个整数对。独立性与小误差尚未推广到无穷多阶。

## 同时同余

[频率范围与双向判据](gamma_gregory_frequency_zh.md)用两个乘法恒等式族排除了中间尺度的系数。取 \(L=\log N,\ s=N^{-3/2}\exp(-NH(1/4))\)。把截断值的整数倍在模 1 下用完全加性函数拟合，在倍数 \(1\le x\le 2^N\) 内的最小一致误差满足
\[
 M_N\asymp\min_{x\in\mathbb Z_{>0}}\left(xs+\|x\gamma\|/L\right).
\]
有理时 \(M_N\asymp s\)，无理时 \(M_N/\sqrt{s/L}\) 的上极限严格正且有限。小系数情形已经包含对常数本身的逼近问题。
