# 欧拉常数、分圆层与消去对数的整数关系

**尚未证明欧拉常数无理。** 本文汇总探索性推导与有理数计算，未经独立审稿，不主张首创。这里的目标是排除某个固定有理数同时符合全部尺度的约束。

[OpenAI 预印本的固定直线判据](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)需要共同的几何呈示。对欧拉积分，随端点变化的分支有无限个独立方向。通过分圆层可以恢复有限维普通周期，但尚未建立极限处所需的共同呈示。

## 如何检验是否走到了无理性证明

[逐列加权的证明](gamma_prevost_weight_zh.md)给出了一个只使用有理矩阵的等价判据。对每个 \(N\)，先将每个素数的对数系数约束为零，再让两个整数 \(S,A\) 记录常数项与调和数项。记实现这两个输出的最小加权长度为 \(q_N\)。无条件有
\[
 \frac{|S\gamma-A|}{\sqrt{(N+1)(N+2)/2}}\le q_N(S,A)
 \ll e^{-3\cdot10^{-7}N}|S|+N^2|S\gamma-A|.
\]
证明上界只用完全加性函数的倍乘关系和 Jacobi 反演，适用于所有整数对。由此得到 \(\gamma\) 无理等价于无穷多个尺度上有两组独立整数对的长度都小于 \(e^{-10^{-7}N}\)。逆向论证用到了无理数的无穷连分数，故还需要独立证明这些尺度存在。

在[单步下降判据](gamma_prevost_martingale_zh.md)中，用有理数比较了第 3 层至第 128 层。125 步全都通过。要得出结论，需要独立证明满足指定下降比例的步骤有无穷多个。仅用单调性不能证明这一点。

[此前的有限分母证书](gamma_five_million_bound_zh.md)给出若 \(\gamma=u/v\) 既约，则 \(v>10^{5000000}\)。该界不排除更大分母。

## 实积分与分圆层

- [原始积分的分支](gamma_prevost_branches_zh.md)在有限维代数联络的解生成域上代数独立。固定端点的数值仍需另行研究。
- [分支的分圆层求和](gamma_prevost_trace_zh.md)和[二进原点余项](gamma_prevost_trace2_zh.md)给出实端与局部端各自的极限。
- [多处原点极限](gamma_prevost_paths_zh.md)给出相同实极限下可变化的局部极限。
- [全素数逐处极限](gamma_prevost_allpaths_zh.md)给出一串共同的分圆层，在每个固定素数处实现指定的局部整数。
- [互素调和和](gamma_prevost_sieve_zh.md)给出跨层算子的两种误差方向和转折尺度。
- [删去一素数](gamma_prevost_omit_zh.md)精确消去了对数，给出符号交替的有理逼近与既约分母渐近式。

## 有理输出与求积代价

- [分圆层的 Fourier 秩](gamma_prevost_fourier_zh.md)给出全部有理输出关系的生成方式。
- [整数分布关系](gamma_prevost_saturation_zh.md)的饱和商被 2 消去。
- [任意有理输出的质量整除性](gamma_prevost_bernoulli_zh.md)把分布关系的分母限制推广至全部对称权重。
- [多个 Bernoulli 阶数](gamma_prevost_power_zh.md)在高度受控且节点分母不超过次数时给出总质量的指数下界。
- [四次整除](gamma_prevost_fourth_zh.md)把总质量的指数下界提高到 \(11/6\)。
- [五次整除](gamma_prevost_fifth_zh.md)用四阶矩补足退化点，合并得到总质量指数下界 \(61/30\)。
- [平移核](gamma_prevost_shift_zh.md)提高解析逼近速率，也改变了清分母的代价。
- [固定节点的平移](gamma_prevost_fixedshift_zh.md)同时给出误差的首项符号及分母的指数增长。

## 二元格与有限核验

- [积分表示与指数速率](gamma_prevost_rate_zh.md)和[平移 Jacobi 公式](gamma_prevost_jacobi_zh.md)给出单列误差。
- [有理矩阵与相继极小值](gamma_prevost_real_zh.md)给出精确计算方法。[逐列加权程序](verify_gamma_prevost_weight.py)将输出改为整数 \(S,A\)。
- [窗口投影](gamma_prevost_window_zh.md)、[三列近似](gamma_prevost_three_zh.md)与[相邻转移](gamma_prevost_transfer_zh.md)处理限制尺度和截断对数的情形。
- [正系数升阶](gamma_prevost_order_zh.md)通过固定多项式给出单调有理数列。其极限在有理情形恢复最简分母的倒数，在无理情形为零。
- [二元型的单步下降](gamma_prevost_martingale_zh.md)用有理计算验证了 125 个连续步骤。
- [归一化与最短方向](gamma_prevost_normal_zh.md)分离了二元型尺度和整数方向变化，并给出中心偏差相对宽度趋于零的证明。
- [极限二元型](gamma_prevost_limit_zh.md)将非零系数表示为正有理级数的倒数。
- [中心误差](gamma_prevost_angle_zh.md)给出相对误差的四分之三次幂界，以及垂直方向的一阶收敛界。
- [按宽度压缩分母](gamma_prevost_farey_zh.md)利用 Farey 邻分数检查分母是否最终固定。

## 小分母与递推

- [四重分母的变形](gamma_prevost_deform_zh.md)与[三重分母的加强](gamma_prevost_cubic_zh.md)检验积分正性、局部数据和对数系数能否单独排除有理极限。
- [二重分母下的唯一延拓](gamma_prevost_rigid_zh.md)与三重分母的变形合起来给出整数幂分界。
- [割平面矩的行列式](gamma_prevost_hardy_zh.md)把具有 Stieltjes 表示时的临界指数确定为 \(\log16\)，等号另论。
- [微分后的矩估计](gamma_prevost_sector_zh.md)和[小分母递推定理](gamma_prevost_recurrence_zh.md)证明了增长率严格小于 \(\log16\) 时的递推限制。
- [连续多行的单值性限制](gamma_prevost_monodromy_zh.md)解释了为何在很多下标上用小系数多项式同时消去对数时，常数项必然消失。
- [一次和二次下标](gamma_prevost_quadratic_zh.md)中，次数加权的单值性约束与大素数的分母检验同时生效。

## 整数实现与卷积分母

- [整数短向量的维数](gamma_prevost_volume_zh.md)给出消去所有素数对数后的线性下界，并说明了投影秩问题。
- [两项整数投影的指数精度实现](gamma_prevost_integer_zh.md)以正负整数次幂联合插值控制实解取整的代价。
- [平方卷积](gamma_prevost_square_zh.md)计算了有理性假设下的非零首项及分母增长下界。
- [线性阶差分](gamma_prevost_linear_zh.md)给出平方卷积分母的指数下界。其首项来自零投影的修正项。
- [移动稀疏支撑](gamma_prevost_sparse_zh.md)通过 Möbius 反演与短区间素数定理给出带符号投影的分母下界。
- [卷积的稠密支撑](gamma_prevost_dense_zh.md)说明可在保持实误差主项时使分母接近通用上界。
- [上一组研究](gamma_eight_report_zh.md)从八阶积分核入手。这里的二元格估计可独立阅读。
[固定 Kummer 类](gamma_prevost_fixedclass_zh.md)构造在固定对数及逐处有理部分趋零时仍可改变实端极限的例子。
[倍率区间的分母](gamma_prevost_band_zh.md)给出不限层数的局部下界。
[宽倍率区间](gamma_prevost_wide_zh.md)用尾和反演与短区间素数定理扩展分母下界。
[非负 Jacobi 坐标的整数实现](gamma_prevost_positive_lift_zh.md)把实数方向的正系数判定提升至整数多项式。
[固定多项式的正分解](gamma_prevost_split_zh.md)给出用二倍伸缩实现指定误差拆分的充要条件。
[精确指定前若干矩](gamma_prevost_faces_zh.md)把拆分推广到前若干矩为零的边界。
[一致逼近和正多项式的面积](gamma_prevost_uniform_zh.md)把全部矩正性加强为逐点正性。
[逐点非负的最优次数](gamma_prevost_degree_zh.md)给出全部正间距至多 1 时的上下界。[高斯求积下界](gamma_prevost_gauss_zh.md)给出显式常数。
[实系数下消去大素数](gamma_prevost_largeprime_zh.md)保持高斯下界的渐近常数。
[两端素数的同时消去](gamma_prevost_smallprime_zh.md)还可以增加小素数条件。
[多项式加权分支的代数独立性](gamma_prevost_weighted_branches_zh.md)也包含在 1 处同时取零的函数族。
[加权同余类](gamma_prevost_weighted_trace_zh.md)给出固定权重的分母增长率和实端首项。
[接近最优次数时的支撑](gamma_prevost_support_zh.md)控制随权重变化的同余层分母。
[带符号的层间组合](gamma_prevost_signed_layers_zh.md)给出固定倍率数下的支撑、分母和差商估计。
[相邻同余层](gamma_prevost_adjacent_zh.md)比较保留总质量和消去长和两种情形。
[窄区间高阶消去](gamma_prevost_cluster_zh.md)保持整数权重和为 1，同时消去总对数和任意固定阶的逆偶次矩。
[变阶窄区间消去](gamma_prevost_cluster_grow_zh.md)允许消去阶随层增长。
[单位总权重的逆偶次矩](gamma_prevost_moment_width_zh.md)给出不加对数约束时的最优区间宽度量级。
[连续逆次矩的整数插值](gamma_prevost_full_moments_zh.md)和[卷积后的幂次级消去](gamma_prevost_power_cluster_zh.md)给出符号可选的两侧逼近。
[立方尺度的直接构造](gamma_prevost_cubic_cluster_zh.md)同时消去对数与下标立方根量级的逆矩。
[降低倍率](gamma_prevost_fivehalves_zh.md)把同时消去阶数提高到下标的五分之二次幂量级。
[接近平方尺度](gamma_prevost_nearsquare_zh.md)结合倍率比的乘法群和插值系数的赋值，达到任意固定小于二分之一次幂的消去阶数。
[平方尺度的证明](gamma_prevost_square_scale_zh.md)给出逆矩与对数同时消去的区间宽度上下界。
[调和数值的有理数格](gamma_prevost_mesh_zh.md)求出保持所有约束的修正步长指数。
[步长与权重高度](gamma_prevost_mesh_height_zh.md)给出两对倍率及次指数高度的实现。
[三倍区间的整数调和投影](gamma_prevost_wide_mesh_zh.md)同时保留平方尺度的逆矩条件。
[支撑素因子及两行证书](gamma_prevost_smooth_zh.md)包含不依赖格约化库的有理核验。
[整数短向量的维数极限](gamma_prevost_height_spectrum_zh.md)给出不同高度下的精确渐近密度。
[投影的实权重代价](gamma_prevost_projection_cost_zh.md)给出有理线性规划的主指数判据。
[投影代价的两个常数](gamma_prevost_cheb_zh.md)用 Chebyshev 节点和双倍率插值求出。
[扇形跳跃和快衰减直线](gamma_stokes_frame_zh.md)给出指数积分的两套矩阵。
































































