# 欧拉常数的八阶整数检验

研究记录，尚未证明 \(\gamma\) 无理。这里给出一个等价整数检验和一些小规模实例。证明未经独立审阅。

[切向量与二进轨道](gamma_tangent_kummer_zh.md)讨论将普通对数路径用于指数积分时的限制。[四阶有理修正](gamma_double_report_zh.md)之后，先利用[六阶核](gamma_six_kernel_zh.md)获得[整数目标](gamma_six_integer_zh.md)和[最小支撑](gamma_six_optimal_zh.md)。[六阶核验](verify_gamma_six.py)包括 1026 个差分和 253 组分母。

## 八阶结果

[八阶核](gamma_eight_kernel_zh.md)把三种伸缩的四阶差分一起使用，从 88 列的秩得到二次取整界。[精确步长](gamma_eight_mesh_zh.md)说明二倍伸缩已经给出所需分母。[整数目标](gamma_eight_integer_zh.md)在 \(0<\delta=a-s\gamma\le1\) 且 \(s^3\delta/\log^{11/3}s\to\infty\) 时构造指定输出。由此得到[无理性等价判据和指数公式](gamma_eight_exponent_zh.md)。

最初推导漏掉 \(C_n\) 中的 \(-35/1728\)，已经在公式和核验程序中补上。差分会消去常数，故仅用秩无法检查这项。实际整数目标会改变 \(35s/1728\)。

## 实例

[秩和分母核验](verify_gamma_eight.py)与[整数解生成程序](verify_gamma_eight_integer.py)使用精确算术。后者取 \(M=2^k\)，在 \(2M\) 放置质量 \(s\)，再加 \([n,2n)\) 上的非负整数重数。参数 `--vectors` 输出所有重数，从 \(\lceil M/k\rceil\) 开始。

| \(k\) | \(s\) | \(a\) | 最小重数 |
|---|---:|---:|---:|
|3|196973|113696|31525|
|4|12585057|7264293|1210237|
|5|805316810|464841479|46456743|
|6|51539744199|29749547719|1670267624|
|7|3298534415679|1903965735949|59972546557|

尚缺无条件的无穷多次可解性证明。
## 正多项式

[完全单调性](gamma_eight_monotone_zh.md)给出一个独立核验常数项的证明。把非负部分和放宽为权重多项式非负，[初步压缩](gamma_eight_compress_zh.md)证明了幂指数上界。[次数下界](gamma_eight_degree_zh.md)和[端点逼近](gamma_eight_filter_zh.md)进一步给出[最优次数量级](gamma_eight_sharp_zh.md)。在给定 \(1\le s(a-s\gamma)\le4\) 时，最小次数为 \(\asymp s^{1/8}(\log s)^{1/16}\)。这个量级定理没有保证存在无穷多对满足前提的整数。
[乘方和卷积](gamma_eight_tensor_zh.md)给出固定乘法卷积的精确分母增长率，以及普通乘方的对数约束与矩阵形式。
## 矩阵比较

[广义特征值](gamma_eight_spectrum_zh.md)的低阶增长率和[单根及条件性超越](gamma_eight_schanuel_zh.md)使用正核。保留总质量以后得到[从上方逼近的矩阵比值](gamma_eight_christoffel_zh.md)。[局部替换](gamma_eight_local_zh.md)、[分支的下一阶](gamma_eight_branch_zh.md)和[模 343 的比较](gamma_eight_343_zh.md)说明同一形式做七进替换时的发散项与有限项。参见[矩阵核验](verify_gamma_eight_local.py)、[对数核验](verify_gamma_eight_branch.py)。
[改变有理核](gamma_eight_tune_zh.md)后，七进对数项可在保持任意有限阶实展开时逐位匹配单位平均。精确七进参数的有理性未知。
## 保持实端展开和局部极限的范围

[正交矩插值](gamma_eight_adelic_zh.md)可同时指定所有固定素数处的目标。[实端平移](gamma_eight_shift_zh.md)说明这种自由可以改变参考常数。对一重分母则有[支撑限制](gamma_eight_rigid_zh.md)与[局部秩加强](gamma_eight_hilbert_zh.md)。[对数矩阵的条件性秩界](gamma_eight_logrank_zh.md)和[调和形式的无条件界](gamma_eight_logsign_zh.md)解释了低秩消去对数的限制。
## 精确消去对数的另一种方法

[Jacobi 二元格](gamma_prevost_report_zh.md)给出了逐列加权的等价判据和反向长度估计。






