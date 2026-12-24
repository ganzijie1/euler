# 欧拉常数研究进展｜矩阵特征根的解析参数与代数无理逼近

接续[正多项式与矩阵谱](gamma_progress_20261223k_zh.md)。尚未证明 \(\gamma\) 无理。以下是无需 OpenAI 预印本的研究推导，仍需独立复核。

## 有理矩阵

取 \(d=n+1=2^{a+1}\)，令 \(\tau_1,\ldots,\tau_r\) 为[调和数矩阵](gamma_laguerre_pencil_zh.md)在 \(\gamma\) 右侧最近的 \(r\) 个根，按递增排列。由[正交多项式判据](gamma_laguerre_simple_zh.md)，全部根为实单根。[模素数分块](gamma_laguerre_local_zh.md)表明每个根的次数均为偶数。

## 逼近

存在二的幂 \(r\asymp\sqrt n\) 使[差分组合](gamma_laguerre_exponential_zh.md)
\[
 Z_n=\sum_{j=1}^r(-1)^{j-1}\binom rj\tau_j
\]
为实代数无理数，在所有二进嵌入下 \(2^a Z_n\) 的剩余属于 \(\mathbb F_4\setminus\mathbb F_2\)，并满足
\[
 |Z_n-\gamma|\le\exp(-c\sqrt n)
\]
其中 \(c>0\) 为固定常数。还可只取 \(0,\pm1\) 权重，保证误差 \(\exp(-c' n^{1/4}/\sqrt{\log n})\)。

推导首先使用[微分矩阵](gamma_laguerre_ladder_zh.md)得到[左右根的中点偏差](gamma_laguerre_midpoint_zh.md)。再通过[复参数估计](gamma_laguerre_strip_zh.md)和[精确相位](gamma_laguerre_phase_zh.md)统一处理连续多个根。[预解式列和](gamma_laguerre_green_zh.md)进一步给出[固定半径解析性](gamma_laguerre_fixed_zh.md)。

## 未解决的问题

[有理目标的反例模型](gamma_laguerre_counter_zh.md)也允许高度受控、次数增长、所有共轭为实数、模 2 有同样二次剩余的快速逼近。必须进一步利用原矩阵的结构，或独立控制整个范数。
