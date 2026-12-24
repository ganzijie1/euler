# 截断多项式的均值、分母与相邻阶关系

接续[同时同余判据](gamma_progress_20261224j_zh.md)。本阶段尚未证明欧拉常数无理。

[导数与均值](gamma_gregory_normalization_zh.md)共同确定截断多项式。初稿曾误把原均值写成零，现已改为 \(\mu_N=-\sum_{k\le N}(1-1/k)g_k\)，修正项才取零均值。系数分母上界已同步修订。[独立计算](verify_gamma_gregory_normalization.py)核对到第 100 阶。

对 \(N=4n+2\) 的完整中段，保留指定取值差分、导数、均值和导数系数分母时，非零共同平移的大小至少呈指数增长。如果放宽为原函数的公共分母约束，[平方多项式积分](gamma_gregory_squareden_zh.md)给出的平移步长为 \(\exp((-0.045228\ldots+o(1))N)\)。

[允许少量导数例外](gamma_gregory_derivativefit_zh.md)后，可实现任意实目标的逼近，保留原均值、导数分母、每个固定正整数处最终任意固定阶正阶导数、固定素数处的极限以及中段余项的全部多项式阶相对精度。构造依赖目标与 \(\gamma\) 之差，只用于判断这些条件的信息量。

[相邻阶递推](gamma_gregory_cross_zh.md)排除了保持原均值的这种端点变化。如果修正项 \(B_N(1)\to c\)，则
\[
 |c|\le\liminf_M\frac1{\log M}\sum_{j\le M}\frac{\|jB_j'-(j-x)B_{j-1}'\|_{L^1[0,1]}}j .
\]
因此逐阶逼近与跨阶信息有不同作用。仍需要把针对有理端点的假设转为独立的算术矛盾。
