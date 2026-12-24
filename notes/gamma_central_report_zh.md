# 欧拉常数无理性研究记录

尚未证明 \(\gamma\) 无理。以下是从平移、局部同余和整数权重出发的研究草稿，未独立审稿，未认定首创性。与 [OpenAI 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)的联系在于尝试用一族平移检测数值关系。[此前的分析](gamma_ein_report_zh.md)指出，在指数积分的无穷远取值上，原点的算术平移还缺少相容性定理。本轮没有使用 Schanuel 猜想本身作为推理前提。

## 总权重为 1 的结果

[前向差分](gamma_forward_unit_zh.md)把总权重精确设为 1。在 \(K=2k\) 时，下标为 \(O(K^2)\)，整数权重绝对值和为 \(e^{O(K)}\)，全部对数消去且可使
\(0<|\gamma-A|\le K^{-K}e^{O(K)}\)，其中 \(A\) 是整数权重的调和数和。若只要求总权重为 1 和对数消去，允许 \(k\) 至 \(2k\) 阶，最大下标的[最终精确最小值](gamma_forward_support_zh.md)为不超过 \(k\) 的最大素数的平方。[联合构造](gamma_forward_joint_zh.md)在最优末端也给出指数高度，误差上界为 \(k^{-k}e^{O(k)}\)。[指定调和值的最小代价](gamma_forward_cost_zh.md)满足
\(\log H(A)=\log(1+k^k|\gamma-A|)+O(k)\)，其中分母整除相应的最小公倍数。另一方面，[调和值投影](gamma_forward_projection_zh.md)证明在宽区间上可以将 \(A\) 调至足够近的任意允许格点，包括有理假设下的 \(\gamma\) 本身。这解释了为什么压缩分母后还需要独立的非零性证明。

## 目前最直接的条件

[有向取整](gamma_central_boundary_zh.md)产生整数 \(j_r^\pm,D_r\)，其中 \(D_r\) 最终含任何固定正整数为因子，并且
\[
 0<j_r^+-D_r\gamma<1+e^{-r},\qquad
 0<D_r\gamma-j_r^-<1+e^{-r}.
\]
间距只能为 1 或 2。若 \(\gamma\) 有理，两侧最终都必须恰好为 1。证明间距为 1 无穷多次与目标等价。现有的严格方向和上界都允许等于 1。

## 怎样构造出小误差

[负平方插值](gamma_central_log_zh.md)在调和数中引入中心差分算子。对 \(j=r,r+1\) 两个阶数，在 \(M/2\le N\le5M\) 上使用整数权重，消掉对数并保持总权重 \(S>0\)。当 \(r(\log r)^4\le M\le r^C\)，所需最小绝对值和 \(H\) 满足
\[
 \log H=r\max(0,\log(r^2/M))+O_C(r).
\]
下界用[单位根的局部赋值](gamma_central_obstruction_zh.md)。上界先解决[总权重](gamma_central_lift_zh.md)，再用[剩余类的转移](gamma_central_height_zh.md)和[形式对数的取整](gamma_central_sharp_zh.md)控制所有系数。特别地在二次规模的区间内，存在可任选误差方向的有理项 \(A\) 与整数 \(S\) 满足
\[
 0<|S\gamma-A|\le r^{-2r}e^{O(r)},\quad
 A=\sum_{N,j}c_{N,j}(H_N-1/(2N)),\quad
 1\le S\le\sum|c_{N,j}|\le e^{O(r)} .
\]
[分母修正](gamma_central_projection_zh.md)计算了固定对数投影下可实现的调和值变化。分母缩小时，保证的误差相应增大。

## 另外两项检验

[双尺度 Bernoulli 和](gamma_bernoulli_window_zh.md)对 \(\gamma+z\log 2\) 在每个充分大的区间 \((N,1.9N]\) 检验素数幂整除。在整数 \(|z|\le e^{0.04N}\) 中至多一个全部通过。仍然可能每次都是 \(z=0\)。[反射检验](gamma_bernoulli_orbit_zh.md)说明平移后余数近乎等频可以与原点反对称同时出现。配套结果有[二进制进位](gamma_binary_jump_zh.md)、[单纯整数矩](gamma_binary_moments_zh.md)和[对数的受限分母](gamma_log_denominator_zh.md)。

[Binet 修正](gamma_pade_all_blocks_zh.md)用稀疏矩替换与交叉项计算任意阶数的奇素数主项。[二次幂部分](gamma_pade_two_zh.md)的分母恰为 \(2^{1+\lfloor\log_2 r\rfloor}\)。[矩行列式](gamma_pade_gram_zh.md)给出清分母整数的增长率。这些是局部算术结果，尚未给出能与误差匹配的整体分母上界。

## 平移究竟能测出什么

[局部同余](gamma_forward_absolute_zh.md)给出误差核的一个非零 Taylor 系数，推出绝对积分为 \(k^{-k}e^{O(k)}\)。[符号分析](gamma_forward_sign_zh.md)表明一次变号足以容纳积分恰为零的情形。[平移检验](gamma_forward_mellin_zh.md)能保证某个正平移仍有这个量级，但平移后会出现新的素数对数。即使假设 Schanuel 猜想，也只得到一批平移的超越次数下界。

[保持原值的构造](gamma_forward_flat_zh.md)允许在指数高度下让前 \(ck/\log k\) 个平移同时极小，符号各自任选。[连续平移的高度](gamma_forward_price_zh.md)给出更精确的结果。当原误差绝对值有 \(k^{-k}e^{-O(k)}\) 的下界时，压低前 \(m=O(k)\) 个平移所需的最小高度的对数为 \(m\log k+O(k)\)。这个下界依赖原误差，无法用于排除原误差等于零。

[所有平移的分辨尺度](gamma_forward_resolution_zh.md)固定合成多项式 \(X\)，比较总系数多项式不同的两组整数权重。在固定且充分大的指数高度界内，所有非负整数平移上的最大积分差，其最小可能值为 \(\exp(-\Theta(k^{3/2}))\)。上界可令密度差非负，因而原积分也严格改变。下界用整数多项式在单位圆盘中的增长控制，只保证某个平移识别两组表示，不能直接识别 \(\gamma\) 的有理性。

[素数分母与原点间距](gamma_forward_spacing_zh.md)同时实现全体平移差至多为 \(e^{-c_\epsilon k^{3/2}}\)，原点差严格非零且至多为 \(e^{-(1-\epsilon)k^2}\)。也可以使原点差恰为零。两组有理项的差的最简分母在非零时至少为 \(e^{(1-\epsilon)k^2}\)，因此这个估计仍然容许 \(\gamma\) 有理。

## 正平移能恢复的数

[倍乘恒等式和递推证明](gamma_forward_recovery_zh.md)给出一个无需 Schanuel 猜想的结论。设合成多项式次数为 \(T\)，\(S\ge4(T+1)^2\)，则
\[
 \mathbb Q(I_1,\ldots,I_S)=
 \mathbb Q(\gamma,\log p\mid p\le S+T,\ p\text{ 为素数}).
\]
单独恢复 \(\gamma\) 只需前 \(3T+2\) 个正平移及有理常数。以 Schanuel 为前提，右边的素数对数已贡献 \(\pi(S+T)\) 个独立量。还缺能区分公共常数取有理数时和实际积分取值时的算术约束。[核验程序](check_gamma_forward_recovery.py)对三个大例子核对倍乘公式，并对三个小例子用精确整数矩阵检验联合秩。

## 平方下标法

[平方位置上的整数部分跳跃](gamma_square_floor_zh.md)把目标化为无穷多个二倍伸缩退出点。[加上对数平移](gamma_square_window_zh.md)后，给定充分大 \(N\)，\(|z|\le N^{1/4}\) 的整数中，至多一项在 \([N,N^7]\) 没有既约跳跃。仍不能排除例外一直为 0。

针对 [Singh 的平方下标线性形式](https://hexagonmath.org/pdf/2612.00661)，[大素数整除](gamma_square_height_zh.md)给出整数权重高度至少为 \(e^{(2\sqrt2-o(1))m}\)，需要 \(A\) 为整数且 \(B\ne0\)。[区间正核](gamma_square_kernel_zh.md)进一步说明若权重多项式在 \([e^{-4},1]\) 不变号，误差至少为 \(e^{0.027m}\)。允许正负抵消的一般情形仍待处理。

[多变量扩展](gamma_square_tensor_zh.md)处理若干线性形式相乘的情况。最高次项保留且最高两项系数为整数时，非负的多变量核仍迫使值至少为 \(e^{0.027m}\)，其中变量数为 \(o(m/\log m)\)。若恰消去一次最高次项，则这一步使用了[相邻平方间素数分布的条件 (S)](gamma_square_sparse_zh.md)。以上均为研究推导，有限核验没有验证条件 (S)。

## 正负矩、伸缩与分母

[两端受限的指数积分伸缩](gamma_lift_remote_zh.md)在最大倍数为最优的 \(p^2\) 时把最小倍数也提高到二次量级。[两侧误差](gamma_lift_endpoint_zh.md)在 \(x=1\) 为 \(e^{-\Omega(M^2)}\)，逼近值仍含指数积分。

[双向矩](gamma_laurent_optimal_zh.md)在总质量 1、整数权重、对数消去及 \(1\le |j|\le d\) 的矩全零时，把所需最大下标的量级确定为 \(d^4\)。[网格投影](gamma_laurent_grid_zh.md)在同一量级的区间上实现全部允许的调和值，带有权重大小估计。[整数检验](gamma_laurent_test_zh.md)使清分母后的误差至多为 \(O(\log d/d^3)\)，仍须证明无穷多次非零。

[相邻素数幂的双分子检验](gamma_laurent_jumps_zh.md)把非零问题改写为无穷多处不整除。[对数平移计数](gamma_laurent_translate_zh.md)给出命中较少的平移数上界，但允许 \(z=0\) 一直例外。[伯努利和低位判据](gamma_bernoulli_bits_zh.md)给出固定素数 2 的等价检验，并说明原始分子的一大段低位可以在指数小的实数扰动下自由变化。

## 实路径上的伯努利积分和单位根塔

[单位根平均](gamma_bernoulli_trace_zh.md)确定了满足整性与解析条件的伯努利系数。[留数公式](gamma_residue_period_zh.md)在每个固定素数的单位根塔上读出实积分中的 \(\gamma\) 系数与相应的素数对数系数。[全部留数和固定后的有理项](gamma_residue_grid_zh.md)仍可以变化。[正积分表示](gamma_residue_positive_zh.md)刻画了可实现的正值。

[五项上逼近](gamma_residue_five_zh.md)给出误差主项与既约分母渐近。用这些有理数的正组合实现给定上逼近，所需总权重有[指数上界](gamma_residue_five_upper_zh.md)。在[混合公式](gamma_residue_mixed_zh.md)中，加入一行不同下标即可得到多项式上界，[素数对筛](gamma_residue_sieve_zh.md)给出匹配的下界。[相邻正差](gamma_residue_coins_zh.md)通过整数消元补足指定的正有理数，[大筛](gamma_residue_coin_sieve_zh.md)进一步降低门槛。[单下标检验](gamma_residue_criterion_zh.md)给出可复算实例，尚未证明所需下标无穷多。

## 固定留数后的正性问题

[积分范数闭包](gamma_residue_closure_zh.md)和[一致范数闭包](gamma_residue_uniform_zh.md)说明固定各层留数仍留有很大的实函数自由度。可用[闭包检验](check_gamma_residue_closure.py)和[一致修正检验](check_gamma_residue_uniform.py)复算有限样例。[窄区间构造](gamma_residue_band_zh.md)及其[检验](check_gamma_residue_band.py)给出小积分。[稀疏修正](gamma_residue_sparse_zh.md)和[一次变号](gamma_residue_sign_zh.md)分析有理假设下积分为零的可能性。[变号证书](gamma_residue_witness_zh.md)附有[检验](check_gamma_residue_witness.py)。

对给定上逼近，[严格负号](gamma_residue_strict_zh.md)及[高度下界](gamma_residue_sign_cost_zh.md)给出次数估计。再要求 Bernstein 系数同号可得[次数量级](gamma_residue_bernstein_zh.md)与[渐近常数推导](gamma_residue_sharp_zh.md)。[有限规划和整数样例](gamma_residue_lp_zh.md)可独立复核。[整数最优化](gamma_residue_optimum_zh.md)说明无理性要求最小值趋零。这里的渐近论证仍是研究稿。

## 有限实矩与全部局部极点

在[有限矩问题](gamma_residue_moment_zh.md)中保持端点和单调性，前 \(N\) 个幂矩公式允许的公共常数偏差量级为 \(N^{-8}\)。[有理换元](gamma_residue_transport_zh.md)能保持原极部，但可能引入新极点。[整系数级数](gamma_residue_integral_series_zh.md)可保持每个素数上全部极点、极部及任意预先指定的有限阶 Taylor 系数。若还要保留复闭圆盘连续性，文中另给出公分母缓慢增长的构造。三者都允许有限矩中的公共常数取附近有理数，未保留原核的全部解析与算术结构。

## 同时保留复延拓和局部正则性

[割平面与公分母](gamma_residue_slit_zh.md)给出行列式门槛 \(4^{2/3}\)，并说明若不控制公分母，可以用整函数调整有限个矩。[最小公倍数级分母的例子](gamma_residue_pi_zh.md)有[分数检验](verify_gamma_residue_pi.py)。在[有限 Laurent 对数类](gamma_residue_logclass_zh.md)内，正则修正的积分恰好组成有理数和有限个 zeta 值的有理线性包。这里的分类限定了函数的表达式，仍不能排除原核的积分为有理数。

[有限对数类的公分母](gamma_residue_logheight_zh.md)给出增长率 \(H_d\)，其中 \(d\) 为实际最高对数次数。[精确系数检验](verify_gamma_residue_logheight.py)覆盖次数 1 到 6、下标至 1200。

## 任意有理对数式及 Mellin 比较

[开圆盘刚性](gamma_residue_rational_zh.md)把上一节分类推广到整个 \(\mathbb Q(x,\log x)\)。[留数约化](gamma_residue_exact_zh.md)处理保留高阶极点而留数为零的情形。[Mellin 比较](gamma_residue_mellin_zh.md)在非零留数只可能位于单位根时，从大奇素数幂的累计留数和多项式中读出实积分形式展开里的 \(\gamma\) 系数。

## 形式运算的边界

[微分的端点系数](gamma_residue_invariant_zh.md)在全导数和幂换元下不变。[有理换元](gamma_residue_substitution_zh.md)及[多对数有理式](gamma_residue_mixedlog_zh.md)推广了形式泛函。[零积分反例](gamma_residue_zero_zh.md)说明形式泛函在整个有理对数式类里不能判断实际积分的零值。

## 连续高层留数的一阶上同调

[初等原函数的限制](gamma_residue_elementary_zh.md)用 Liouville 定理排除一类零积分表达。[有限维投影](gamma_residue_galois_zh.md)与[相邻高层恢复](gamma_residue_recovery_zh.md)比较单层和连续多层。[余不变商](gamma_residue_coinvariants_zh.md)算出扭元，[一阶上同调](gamma_residue_h1_zh.md)给出阶 \(p^N\) 的连接类。[Sen 算子](gamma_residue_sen_zh.md)解释为什么由该类得到的对数平移不能直接提供通常的 Hodge–Tate 扩张。有限检验见[恢复公式](verify_gamma_residue_recovery.py)和[整格及余循环](verify_gamma_residue_h1.py)。

[模商的最高权重](gamma_residue_weights_zh.md)计算固定精度逼近分圆对数平移的代价。[相同权重生成的调和数](gamma_residue_qharmonic_zh.md)给出收敛到 \(\gamma\) 的有理数，但其既约分母的增长超过了误差下降。

[权重插值](gamma_residue_interpolation_zh.md)解释最优精度与常数项。[同时逼近](gamma_residue_uniformlog_zh.md)给出同一有理多项式在所有奇素数达到局部精度所需的次数，以及[系数高度的代价](gamma_residue_logcost_zh.md)。有限复核见[权重与分母](verify_gamma_residue_weights.py)和[局部次数限制](verify_gamma_residue_uniformlog.py)。

[实极限的自由度](gamma_residue_archlog_zh.md)同时保持全部素数的局部精度。[最小公倍数约束](gamma_residue_lcmlog_zh.md)保持自然的公分母上界和系数符号，仍允许实极限变化。见[整数检验](verify_gamma_residue_lcmlog.py)。

[精细网格](gamma_residue_loggrid_zh.md)进一步把允许的实端点间距降至 \(1/L_D\)。三组有限实例中该间距乘公分母恰为 1，仍未给出排除有理数所需的严格内点结论。

## 仿射平移与共轭分支

[仿射余循环](gamma_residue_affine_zh.md)的一次矩给出 Kummer 类。[代数纤维](gamma_residue_fiber_zh.md)实现 7 处满秩的二进平移，但只有一个分支趋向目标。[多数分支](gamma_residue_bulk_zh.md)及[全部分支](gamma_residue_allfiber_zh.md)的修正可使共轭逼近比例趋于 1。[有理极限对照](gamma_residue_rational_limit_zh.md)说明满秩、全部共轭逼近、相同的高度主项仍与有理极限相容，附有[球算术验证](verify_gamma_residue_fiber.py)。

[全局范数与伽罗瓦像](gamma_residue_norm_zh.md)说明两族在各固定层有相同的仿射矩阵像，仍可以借助范数区别逐个伽罗瓦元的作用。

## 逐层相容的端点

[同一座塔](gamma_residue_same_tower_zh.md)可以保持全部对数坐标。[同时要求范数和迹相容](gamma_residue_coherent_zh.md)并使高度趋近下界时，指定实分支仍可逼近任意目标，见[球算术检验](verify_gamma_residue_coherent.py)。[共轭分支比例](gamma_residue_density_zh.md)给出保持迹关系时的比例限制。[实区间上的一致逼近](gamma_residue_arc_zh.md)及[端点采样](gamma_residue_sampling_zh.md)量化了要求同一组多项式跨多个端点工作的额外代价。

[离散共轭点上的差商与均方估计](gamma_residue_branches_zh.md)给出另一种限制，适用于多项式次数较低或系数很小的情况。特别是对上文指定分支的高精度构造，误差小于固定阈值的分支比例至多为 \(O(n^2/2^n)\)。

## 把有理性化为有限整数求积问题

[乘法公式](gamma_quadrature_log_zh.md)可以消去对数。[逐素数构造](gamma_quadrature_surjection_zh.md)说明允许多项式大小的节点分母时，任意整数输出都能精确实现。[实权重的整数化](gamma_quadrature_round_zh.md)和[最小权重估计](gamma_quadrature_cost_zh.md)将误差与权重的增长联系起来。

[多重网格证明](gamma_quadrature_polynomial_zh.md)进一步得到，对固定整数 \(s\ne0,a\)，若 \(s\gamma=a\)，则任意次数都有多项式大小的整数权重。若 \(s\gamma\ne a\)，权重至少按 \((3+\sqrt8)^n\) 增长。缺口是独立排除前一种情形。

[节点分母下界](gamma_quadrature_support_zh.md)给出每个合适素数须出现的次数。对上述多重网格解族，总变差至少为 \(\gg(n/\log n)^{3/2}\)。[同时指定局部输出](gamma_quadrature_congruences_zh.md)说明放宽整体整数条件后，所有不超过 \(n^C\) 的素数幂处的余数可以任意指定，同时保持多项式大小和极小的非零误差。额外分母来自更大的素数，清除它们后误差上界过大。

[限定分母后的增长率](gamma_quadrature_threshold_zh.md)把输出分母限制为 \(\operatorname{lcm}(1,\ldots,n)\) 的因子。取 \(s=1\) 时最小权重的 \(n\) 次方根上极限在有理情形为 1，在无理情形为 \((3+\sqrt8)/e\)。

## 直接逼近 digamma 函数

[端点下界](gamma_quadrature_endpoint_zh.md)说明对任意正整数倍和次数 \(n\) 的整系数多项式，一致误差和绝对积分都至少是 \(\exp(-O(n\log\log n/\log n))\)。[原函数取整](gamma_quadrature_primitive_zh.md)构造出积分为整数的逼近，误差至多为 \(\exp(-c\sqrt{n\log n})\)。导数的端点关系迫使这类误差在开区间内变号，现有论证允许有向积分为零。

[关于中点对称](gamma_quadrature_symmetric_zh.md)后只需控制奇数 ζ 值。若固定偶数 \(q>0\) 满足 \(2q\gamma\in\mathbb Z\)，则误差趋近零时至少两次变号，且[恰好两次变号](gamma_quadrature_two_changes_zh.md)可以实现。[固定倍数的最佳精度](gamma_quadrature_optimal_zh.md)进一步给出在这个假设下最小一致误差为 \(\asymp_q n^{-4}\)。因此同一精度和变号限制与有理假设可以相容。

## 有限阶微分系统与平移

[仿射换元](gamma_quadrature_affine_zh.md)及[代数换元](gamma_quadrature_algebraic_zh.md)下，有限个归一化 digamma 函数及其导数的线性组合若满足有限阶代数线性微分方程，则零阶项显式的 \(\gamma\) 系数相消。对[对数 Gamma 的有理式](gamma_quadrature_loggamma_zh.md)可用解析延拓产生逐坐标平移。[正则奇点条件](gamma_quadrature_regular_zh.md)将剩余部分限制到系数为复亚纯函数的对数多项式。

[有理仿射参数下的常数域](gamma_quadrature_shiftfield_zh.md)给出差分代数证明。在文中列出的输入范围内，即使允许不规则奇点，满足有限阶线性微分方程的表达式也只能保留普通指数的有限和及有理函数系数。显式加入 \(\Gamma'\) 会直接引入 \(\gamma\)。这些结论尚未确定数值 \(\gamma\) 的算术性质。

[归一化 Gamma 的常数域](gamma_quadrature_normalized_zh.md)计算出由 \(N(z)=e^{\gamma z}\Gamma(z)\) 的非常数有理仿射换元及导数生成的微分域，其全部复常数为 \(\overline{\mathbb Q}(\pi,\log p,\sqrt{2\pi e^\gamma}:p\text{ 素})\)。[只取原点伸缩](gamma_quadrature_germs_zh.md)时，正有理伸缩只能产生代数常数，允许负有理伸缩时恰为 \(\overline{\mathbb Q}(\pi^2)\)。

## 交集与有限阶信息

[整数平移交集](gamma_quadrature_intersection_zh.md)和[有理系数判据](gamma_quadrature_direction_zh.md)将有理性化为正有理伸缩的两个微分域的交集问题。[原点逼近](gamma_quadrature_balanced_zh.md)允许公共子域中的函数匹配任意有限阶展开。

[双向矩构造](gamma_quadrature_twosided_zh.md)使用两组零矩空间的张量积，在整数权重和有理节点分母都为多项式大小时，分别指定正负幂矩并消去对数。[精确检验](verify_gamma_twosided.py)核对了整数插值矩阵及矩投影，未验证渐近的取整上界。[Mellin 变换](gamma_quadrature_mellin_zh.md)把 \(\gamma\) 写成公共子域中同一个函数的两个积分之比。

[有限截断](gamma_quadrature_tail_zh.md)的 Mellin 零阶积分恒为零，加入连续尾项后，对数矩恢复 \(H_m-\log m\)。因此有限层非零不能直接传给极限。

## 整数乘积下标与权重

[四个及以上因子](gamma_inverse_tensor_zh.md)和[三个因子](gamma_inverse_tensor_three_zh.md)给出 \(n\asymp_t d^t\) 上的单位总质量、对数和零、前 \(d\) 个倒数矩消失的整数权重。总变差至多 \(d^d e^{O_t(d)}\)，调和数误差可取任一严格符号，大小为 \(d^{-(t-2)d}e^{O_t(d)}\)。

[双因子的局部证明](gamma_inverse_tensor_two_zh.md)与[按根数改进](gamma_inverse_tensor_sharp_zh.md)给出二次规模的下标和严格指数小误差。若 \(C\ge8\) 为固定整数，可取 \(n\in[(Cd)^2,(32Cd)^2]\)，误差绝对值不超过 \((32/(\pi eC)+o(1))^d\)。

[格成员检验](verify_gamma_tensor_two.py)在 \(d=2,\dots,20\) 采用区间 \([d,9d]\) 和不同的两条边际。[整数矩阵取整检验](verify_gamma_tensor_round.py)采用区间 \([2d,8d]\) 和相同的两条边际。两项检验的区间都比渐近证明更窄。前者只检验整数可解性，后者逐项构造权重并用有理算术检验边际和倒数矩。

| \(d\) | 原矩阵最大二进制位数 | 取整后最大二进制位数 | 调和值分母二进制位数 | 有向误差约值 |
|---|---|---|---|---|
| 2 | 613 | 10 | 359 | \(-7.48\times10^{-7}\) |
| 4 | 12533 | 24 | 1478 | \(-7.23\times10^{-13}\) |
| 6 | 48821 | 40 | 3299 | \(3.28\times10^{-18}\) |
| 8 | 157553 | 56 | 5910 | \(2.92\times10^{-22}\) |
| 10 | 365738 | 75 | 9285 | \(-4.23\times10^{-27}\) |

控制矩阵权重尚未给出足够小的调和值分母。

[大素数检测](gamma_inverse_tensor_primes_zh.md)及[矩形网格精确投影](gamma_inverse_tensor_projection_zh.md)给出 \(D=\operatorname{lcm}(1,\ldots,L(L+1))\) 时的完整调和值群 \(D^{-1}\mathbb Z\)。[整数计算](verify_gamma_tensor_projection.py)在六个较窄的网格上验证了生成元，并核对 48 个单极点公式。[初始修正上界](gamma_inverse_tensor_lift_zh.md)、[逐素数下降](gamma_inverse_tensor_descend_zh.md)、[混合修正](gamma_inverse_tensor_split_zh.md)和[高阶差分](gamma_inverse_tensor_high_zh.md)逐步得到任意指定有理输出 \(b\in D^{-1}\mathbb Z\) 的修正总权重至多 \((1+|b|)d^{2d}e^{O_C(d)}\)。大素数层的改变量可控制得很小，余下层的输出与方向尚未同时控制。

[半整数留数](gamma_inverse_tensor_residue_zh.md)给出整数幂的精确提取公式，[322 项精确检验](verify_gamma_residue_powers.py)覆盖 \(2\le d\le24\)。[修正的最新上界](gamma_inverse_tensor_final_zh.md)降为 \((1+|b|)d^d e^{O_C(d)}\)。在[线性长度区间](gamma_inverse_tensor_linear_zh.md)里，指定非零调和值的最小权重为 \((d^d+|b|)e^{O_C(d)}\)，下界由[各坐标的整除限制](gamma_inverse_tensor_lower_zh.md)给出。在二次下标范围内，现在可同时保持质量 1、消去全部对数和前 \(d\) 个倒数矩、指定整数输出并保持同一权重量级。但修正引入了较小的下标，尚不能保留严格的小误差。

[线性区间的高度下界](gamma_inverse_tensor_lower_zh.md)和[精确调和值群](gamma_inverse_tensor_linear_zh.md)证明，在 \(16(A+d+1)\le L=O(d)\) 时，区间 \([A,2L]\) 上零质量、零对数和且前 \(d\) 个倒数矩消失的整数权重可以精确实现每个 \(b\in\operatorname{lcm}(1,\ldots,2L-1)^{-1}\mathbb Z\)。非零输出所需最小权重为 \((d^d+|b|)\exp(O(d))\)，双向估计成立。

[上半圆盘估计](gamma_inverse_tensor_local_zh.md)表明，若一个非零线性范围内的齐次倒数矩修正与额外权重的支撑不相交，且总变差至多 \(d^de^{O(d)}\)，则 Binet 核的绝对积分至少为 \(d^de^{-O(d)}\)。所以修正后即使有向误差很小，也必涉及大幅抵消。

## 多个调和值与高次对数

[多矩留数](gamma_inverse_tensor_multi_zh.md)、[同时指定多个调和值](gamma_inverse_tensor_massmulti_zh.md)和[权重界](gamma_inverse_tensor_massmulti_sharp_zh.md)把一个输出推广到固定个数的连续输出。另有[局部精确检验](verify_gamma_tensor_packet.py)。在齐次问题中，[光滑数构造](gamma_inverse_tensor_many_zh.md)允许消掉近线性个矩，[固定区间结论](gamma_inverse_tensor_dickman_zh.md)给出了关于区间长度的指数。

[一次对数](gamma_inverse_tensor_cubic_zh.md)与[高次对数](gamma_inverse_tensor_logpower_zh.md)的正幂条件给出下标阈值 \(N\sim(s+1)^{2r+1}\)。这里高阶下界对形式对数无条件，对实际对数采用 Schanuel 命题。[加入倒数矩](gamma_inverse_tensor_highlog_zh.md)后上界为 \(O_r(d^2(s+1)^{2r+1})\)，沿部分参数序列达到同阶下界。[固定阶对数与双向指数逼近](gamma_inverse_tensor_band_zh.md)直接在二次下标区间上给出无条件构造。其误差可以指定严格符号，尚无充分的分母控制。

[任意固定阶的形式对数条件与多个调和值](gamma_inverse_tensor_full_zh.md)可以同时满足，保持下标介于 \(d\) 和 \(C_{s,r}d^2\) 之间、权重至多 \((1+|b|+\max |a_h|)d^d e^{O_{s,r}(d)}\)。[局部同余检验](verify_gamma_tensor_full.py)通过 8 组共 114 项。由此可见，在此范围内增加任意固定阶的对数矩仍然允许有向误差精确为零，不能单靠这些矩推出矛盾。

[把局部极点移动到二次区间](gamma_inverse_tensor_far_zh.md)仍可实现任意允许的输出，代价是权重上界增大。[单个调和值的估计](gamma_inverse_tensor_far_scalar_zh.md)在一次形式对数下给出 \((1+|b|+|a_0|)d^{4d}e^{O(d)}\) 的上界。连续 \(O(d)\) 个差分方向中只有有界个关系格极小值可能超过 \(d^{\epsilon d}\)，最大的极小值尚未控制到该量级。

[二次位置的线性长度区间](gamma_inverse_tensor_far_lower_zh.md)需要至少 \(d^{2d}e^{-O(d)}\) 的非零权重，在[更宽区间](gamma_inverse_tensor_far_smooth_zh.md)内零质量解可以小很多。[任意平移区间上单位质量的判据](gamma_inverse_interval_zh.md)给出只消去倒数矩时的充要条件，[440 组整数格比较](verify_gamma_inverse_interval.py)全部吻合。

[单位质量的非零下标数](gamma_inverse_sparse_zh.md)为 \((1/2+o(1))d^2/\log d\)，[形式对数矩](gamma_inverse_sparse_log_zh.md)及[远区间版本](gamma_inverse_sparse_far_zh.md)有同一主项。后两者要求可用的下标上限常数足够大，尚不同时控制权重。

[缺口网格上的短关系](gamma_inverse_grid_holes_zh.md)允许额外丢失少数行，尚未处理所有必需的素数倍数。另一路用[整数多项式](gamma_inverse_cheb_filter_zh.md)消去大素数幂，绝对积分上界降到 \(\exp(d\log d-0.4205T+O(d))\)，包括[有理数证书](verify_gamma_cheb_filter.py)。[单个方向](gamma_inverse_cheb_lower_zh.md)和[同幂次的平移组合](gamma_inverse_cheb_sum_zh.md)的绝对积分都得到双向估计。有向调和值在[线性数目平移](gamma_inverse_cheb_signed_zh.md)、[对数数目平移](gamma_inverse_cheb_saddle_zh.md)中有最大值下界。对[单次素数幂修正](gamma_inverse_cheb_pair_zh.md)可以只用两个相邻平移。这些下界尚不能保证最终带分母限制的有向误差非零。
