# 伸缩权重与 Gregory 分母的阶段结论

本轮研究稿的结论涉及具体逼近序列。欧拉常数无理性仍未证明。

## 固定权重

给定非零整数多项式 C，令
\[
 S_{n+1}=\sum_{j=1}^n\frac1j[z^j]\frac{z C(1-z)}{-\log(1-z)} .
\]
[系数分块与进位](gamma_gregory_digit_zh.md)给出有限同余，[加总](gamma_gregory_factorial_zh.md)得自然密度一的 n 上 \(\log\operatorname{den}(S_{n+1})\sim n\log n\)。对[每个充分大的 n](gamma_gregory_uniformthird_zh.md)，下界为 \(\tfrac13 n\log n-O_C(n)\)。结合[积分比值](gamma_gregory_unique_zh.md)，固定消对数权重的直接截断不能通过清分母得到趋于零的整数线性式。

## 变化的权重

[二、三倍组合](gamma_ein_scale_twothree_zh.md)给出实权重范数的严格指数改进，且[支撑可以略缩短](gamma_ein_scale_short_zh.md)。[绝对余项下界](gamma_ein_scale_gregory_zh.md)及[素数限制](gamma_gregory_pcancel_zh.md)表明，当 \(M=2d\) 时整性与绝对余项有界共同要求 \(N\gg d^2\)，允许密度零的例外长度。

[显式二倍伸缩族](gamma_ein_scale_signed_zh.md)有精确的有符号余项渐近式。[长截断估计](gamma_gregory_uniformthird_zh.md)排除了该族直接清分母的所有长度。进一步约去公因子时，[奇质量二进筛选](gamma_gregory_tree_zh.md)把候选长度限制在对数级稀疏集合。[下一层系数](gamma_gregory_logdigit_zh.md)可能消失，仍缺能控制全部例外的方法。

## 尚未转移的步骤

[指数周期的适用范围](gamma_openai_period_scope_zh.md)说明普通周期关系沿轨道保持的结论尚不能直接作用于欧拉动机。上述截断计算没有解决这个问题。
