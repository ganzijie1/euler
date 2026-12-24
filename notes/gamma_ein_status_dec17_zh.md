# 欧拉常数无理性研究进度

尚未证明 \(\gamma\) 无理。以下为本轮研究稿，尚待独立核查，不主张首创。总索引见[研究汇总](gamma_ein_report_zh.md)。

## 可以直接用于欧拉常数的结论

此前的[两份整数证书](gamma_million_bound_zh.md)已排除既约分母不超过 \(10^{1000000}\) 的有理值。这个有限结论不排除分母更大的候选。

本轮在[阶乘序列](gamma_floor_density_zh.md)中检验
\[
 \|(\lfloor e n!\rfloor-1)\gamma\|<e^{-n}.
\]
在任意连续 21 个正整数内至多出现两次。这里用到了前缀区间计算、相邻间距多项式的根分离及结式界。若能对每个固定跨度证明充分远时至多两次，就能排除所有有理分母。已证的固定跨度结论在包含 \(\gamma\) 的小开区间内稳定，因而也容许有理数。

## 从原点到边界

借鉴 Schanuel 证明中算术消失阶与平移方向的做法，在原点对指数积分的级数使用[多方向截断](gamma_ein_joint_partial_zh.md)，在无穷远使用[重复取值](gamma_ein_repeated_value_zh.md)。由此得到[支撑限制](gamma_ein_support_budget_zh.md)。交换两个变量即可构造同时满足这些限制的非零多项式，尚缺独立保证边界有非零值的办法。

[小圆弧](gamma_ein_swept_arc_zh.md)改用两个不同的实指数衰减率，自动选出一个非零系数多项式 \(A\)。在 \(T\sim s^{0.51}\) 时，若 \(\gamma=r\)，经过 1 的小弧给出
\[
 \operatorname{ord}_1 A\gg T\log\log s/\log s.
\]
其中关键的[圆分因子估计](gamma_ein_cyclotomic_quant_zh.md)通过平方自由数之间的加权求和控制第一个非零 Taylor 系数。[整数验算](verify_gamma_cyclotomic_energy.py)核对了 92 个判别式、158 条边和 160 个导数范数。该重数下界和现有高度上界相容，按[重根构造](gamma_ein_rate_root_zh.md)的计数也可在小弧模型中同时要求全部系数含有 \(\lfloor T\rfloor\) 重根。

## 有理逼近及其分母

[五阶轨迹](gamma_cmf_outer_zh.md)的第二个有理比值在 \(n=800\) 时误差约为 \(7.34\cdot10^{-312}\)，但既约分母有 5829 位。在[分母估计](gamma_cmf_outer_height_zh.md)和[振荡推导](gamma_cmf_outer_phase_zh.md)成立的前提下，除可能的稀疏下标外，乘回既约分母的绝对误差趋于无穷。要证明无理性需要非零且趋于零的整数线性形式。
