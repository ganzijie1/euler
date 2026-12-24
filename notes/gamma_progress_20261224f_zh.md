# 正 Bernstein 表示、Gregory 余项与有限夹逼

接续[截断积分的研究](gamma_progress_20261224e_zh.md)。[带符号积分](gamma_ein_shift_signed_zh.md)可用[截断对数整性](gamma_ein_shift_lift_zh.md)精确提升，保留同一有理项且降低权重代价。短窗口保留某个素数幂的条件由[局部行列式](gamma_ein_shift_primewindow_zh.md)给出。

另一条线从 [Singh 第 9 节](https://hexagonmath.org/pdf/2612.00661) 的多项式积分出发。在双次数 n 的未归一化 Bernstein 基上，要求坐标为非负整数，右上角坐标为零，逐整数消去全部对数。记积分为 \(A\gamma-B\)。

* [任意次数的像](gamma_sondow_positiveimage_zh.md)恰好由 \(A\gamma-B>0\) 决定，其中 A 整、B 有理。固定 n 可用[双曲线平均及差分](gamma_sondow_positiverate_zh.md)构造。对固定奇数 A，允许格分母时最小正值为[一阶倒数量级](gamma_sondow_positivebound_zh.md)。
* [Mellin 变换](gamma_sondow_balancecone_zh.md)将实系数极值化为 \(2n\) 变量的有理线性规划。对可用分母，留 \(108/n\) 的余量足够转成同次数的非负整数表示。实数规划在两个方向可达 \(O(1/(n\log n))\)，见[差分推导](gamma_sondow_realrate_zh.md)。更短的[Gregory 正展开](gamma_sondow_gregorycone_zh.md)还把下侧改进至 \(O(1/(n\log^2n))\)。其直接清分母被素数平方阻碍。
* [奇数下标](gamma_sondow_positivecriterion_zh.md)与[同次数小数部分](gamma_sondow_gregorytest_zh.md)给出等价判据。已知有限夹逼使第二个判据在任意晚的固定长度区间内都有满足固定精度的例子，尚不能让精度任意提高。

这些推导属研究稿，未证明 \(\gamma\) 无理。
