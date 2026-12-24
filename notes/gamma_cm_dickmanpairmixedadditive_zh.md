# 最小权重的加性误差

固定 \(\lambda>4,\ M=\lceil\lambda a\rceil\)。[最小权重与欧拉常数](gamma_cm_dickmanpairmixedconstant_zh.md)中的一致估计可改进为
\[
 0\le H_a(\rho)-\frac{|\gamma-\rho|}{S_a}\le O_C(a^2)
\]
对所有 \(|\rho|\le C,\ M!\rho\in\mathbb Z\) 成立。这里 \(S_a=\sum_{i,d} E_d(b_i)\) 使用全部三组正积分，没有将它换成渐近主项。

## 几乎达到正性下界的实权重

取 \(4<\lambda_1<\lambda_2<\lambda,\ m=\lfloor\lambda_2 a\rfloor,\ I=[a,\lfloor\lambda_1a\rfloor]\cap\mathbb Z\)。对每个尺度，在 \(I\) 上全取同一权重 \(h\)，在 \(m\) 上取
\[
 g_i=(\mathbf1_{i=1}-h\sum_{d\in I}V_d(b_i))/V_m(b_i).
\]
这使 \(S_1=1,S_2=S_3=0\)（此处下标 1 至 3 表示三个尺度的输出）。记
\[
 F=\sum_i\left(\sum_{d\in I} E_d(b_i)
 - E_m(b_i)\frac{\sum_{d\in I}V_d(b_i)}{V_m(b_i)}\right),
 \qquad G=E_m(1)/V_m(1).
\]
令 \(h=(\gamma-\rho-G)/F\)，则这些实权重的有理项输出恰为 \(-\rho\)。由[正积分总量与单项估计](gamma_cm_dickmanpairmixedconstant_zh.md)，\(V_d(b)=\exp(2\sqrt{bd}+O(\log d))\)，故每个比值 \(\sum_{d\in I}V_d/V_m\) 为 \(O(e^{-c\sqrt a})\)，且
\[
 |F-S_a|+|G|\le\exp(-2\sqrt{\lambda_1a}+O(\log a))=o(S_a^2).
\]
这里正是 \(\lambda_1>4\) 的用处。故 \(h=(\gamma-\rho)/S_a+o(1)\) 一致成立，所有实权重的绝对值至多 \(|\gamma-\rho|/S_a+O(1)\)。

## 在保留上述形状的条件下整数化

记实权重的投影为 \(Z=(z,Y_1,Y_2,Y_3)\)。对这个目标用[四行舍入](gamma_cm_dickmanpairmixedfourcut_zh.md)，取上端 \(M_0=\lceil(4+\epsilon)a\rceil<M\) 及原文给出的稍大于 \(a\) 的起点。所得整数可达投影 \(Z'\) 满足
\[
 \|Z'-Z\|\le e^{-c a\log a},\qquad
 |\mathcal L(Z')-\mathcal L(Z)|=o(1/a!).
\]
这两条舍入界只涉及增量，适用于任意实目标。所得整数表示补零到 \([a,M]\)。在每组实权重的 \(a,a+1\) 两处微调以使投影为 \(Z'\)，所需改动至多 \(e^{O(\sqrt a)}\|Z'-Z\|=o(1)\)。再用[核基舍入](gamma_cm_dickmanpairmixedtriple_zh.md)，得到有相同投影的整数权重，每个位置与初始实权重相差 \(O(a)\)。

## 先用尺度 4 消除舍入误差

此时 \(\mathcal L\) 的误差已经足够小，但在尺度 2 和 4 处直接舍入的 \(B_d\) 误差上界含 \(4^a\)。由实权重的确切输出和坐标逐项改动量 \(O(a)\)，当前 \(|U+\rho|\le O(4^a/a!)\)。

对尺度 4 用中心 \(d\) 的[三项递推](gamma_cm_dickmanpairmixedlag_zh.md)可改变 \(U\) 的步长为
\[
 g_d(4)=4^d(d^2-7d-4)/(d+1)! .
\]
从 \(d=a+1\) 到 \(2a\) 依次减去最近整数倍，初始步长与 \(4^a/a!\) 同阶，以后相邻步长比值为 \(O(a)\)。故各步倍数为 \(O(a)\)，每一位置累计只改变 \(O(a^2)\)。最后误差至多 \(g_{2a}(4)/2=o(1/a!)\)。因 \(M!\rho\) 整，再作[尺度 1 的平滑整数修正](gamma_cm_dickmanpairmixedsmooth_zh.md)，权重只增加 \(O(a^2)\)。这就得到所述上界。下界由正性直接成立。

这给出纯整数优化与实距离的统一误差估计。特别地，一阶误差中需要保留尺度 2 的贡献，因为其总量相对于 \(S_a^2\) 指数增长。
