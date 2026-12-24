# 反射配对后的整数线性式与素数检验

取奇素数 \(p\ge5,\ N=p-1\)。用[反射配对](gamma_gregory_mirror_zh.md)的相同权重，允许任意符号。令 \(v_m=v_{p-m}\)，要求
\[
 \sum v_m\log m=0,\quad B=\sum v_m A_N(m)\in\mathbb Z,\qquad q=\sum v_m.
\]
则 \(B=\sum v_m A_p(m)\)，由[素数长度的分子同余](gamma_cm_gregoryprime_zh.md)有
\[
 p\mid q,\qquad B\equiv-q/p\bmod p.
\]
此外对 \(p/2<r<p\) 的每个素数 r，[首个分母公式](gamma_cm_gregorybands_zh.md)在 \(N<2(r-1)\) 时给出 \(r\mid\sum m v_m=pq/2\)。端点 \(2(r-1)=N\) 不在公式范围内，渐近时可以略过。因此非零质量已须满足 \(\log|q|\ge(1/2-o(1))N\)。

## 计算结果

[整数权重搜索](check_gamma_gregory_mirrorint.py)在 \(m\ge\lceil N/4\rceil\) 且 \(p-m\ge\lceil N/4\rceil\) 上，用二项式系数倒数作为权重代价。[独立复核](verify_gamma_gregory_mirrorint.py)重算素因子指数、级数除法至 \(2N\) 并用有理数估计剩余尾项。以下每行均为找到的一对整数，最后一列为截断到 \(2N\) 后的剩余上界，近似数的显示舍入另计。

| p | \(q/p\bmod p\) | \(B\bmod p\) | \(q\gamma-B\) 约值 | 尾项上界 |
|---:|---:|---:|---:|---:|
|227|92|135| \(-1.78329\cdot10^{-10}\) | \(6.76\cdot10^{-30}\) |
|263|92|171| \(1.04828\cdot10^{-6}\) | \(1.57\cdot10^{-29}\) |
|307|119|188| \(-8.44521\cdot10^{-13}\) | \(1.82\cdot10^{-39}\) |
|317|221|96| \(-3.77099\cdot10^{-11}\) | \(4.28\cdot10^{-38}\) |

若能对无穷多个 p 证明 \(p^2\nmid q,\ q\gamma-B=o(1)\)，则有理假设 \(\gamma=a/d\) 将迫使 \(aq=dB\)，进而 \(p\mid d\)。目前缺少无穷多素数上的构造。
