# 从原点的素数同余到欧拉常数的无穷远取值

尚未证明 \(\gamma\) 无理。以下为研究稿，未独立审稿，未主张首创性。已有[五百万位整数证书](gamma_five_million_bound_zh.md)表明，若 \(\gamma=a/b\) 为既约分数，则 \(b>10^{5\,000\,000}\)。

## 与原始问题的联系

[OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)和[周期比较预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)启发了这里对平移方向与消失阶的研究。这里没有用它们的主定理推导数值结论。指数积分在无穷远有不规则奇点。[张量关系](gamma_laplace_tensor_zh.md)允许改变一阶常数，[正则奇点子商](gamma_affine_regular_zh.md)则丢失对应平移。

记
\[
 f(w)=\sum_{l\ge1}\frac{(-1)^{l-1}w^l}{l\,l!},\qquad
 C_j(w)=(24+j)f(w^{23+j})-(23+j)f(w^{24+j}).
\]
对每个 \(1\le j\le24\)，沿正实轴 \(C_j(w)\to\gamma\)。这给出同一极限下的不同算术坐标。

## 算术消失阶

由[每轮消去两个变量的证明](gamma_ein_pair_reduction_zh.md)和[三变量下包络](gamma_ein_odd_zh.md)，固定 \(2\le m\le24\) 个不同坐标，取总次数至多 \(s\)、系数为 \(0,\pm1\) 的非零多项式。则
\[
 \max_P\operatorname{ord}_{w=0}P(C_{j_1},\ldots,C_{j_m})
 =s^{m/2+o(1)} .
\]
上界用素数赋值选择最低项，下界用抽屉原理。这里的最大值和无穷远的极限是两个不同的问题。

[高阶同余](gamma_ein_prime_jets_zh.md)由[792 个算例](check_gamma_ein_prime_jets.py)核对，[权重比较](check_gamma_ein_weight.py)检验了 2,024,575 个比较和六个有并列项的例子。有限计算不代替证明。

## 一项仍未满足的充分条件

给定固定有理数 \(0<r<1\)，设 \(s=\lfloor X^{0.19}\rfloor\)，\(L=\lceil1000sX^2\rceil\)。取坐标集合
\(J=\{1,\ldots,22,24\}\)，对前 22 个置 \(D_j=C_j-r\)，最后取 \(D_{24}=C_{24}\)。若对任意大的 \(X\) 能找到整系数 \(P\) 同时满足
\[
 \deg P\le s,\quad \log H(P)\le X^{0.067},\quad
 \operatorname{ord}_0 P(D)\ge L,\quad
 P(Y_1,\ldots,Y_{10},0,\ldots,0,Y_{24})\ne0,
\]
则 \(\gamma\ne r\)。证明见[边界取值](gamma_ein_skeleton_zh.md)，最后一个坐标未平移时将圆周取值 \(v\) 改为对准 \(v-\gamma\)，因 \(1-\gamma>0\)，估计一致。

前三项可以满足。所需最小对数高度为 \(X^{0.01+o(1)}\)，上下界分别用抽屉原理和奇数维估计。只用 22 个及以下的坐标时，下界为 \(X^{0.10-o(1)}\)，超过允许高度。单靠线性代数也能确保第四项加上次数、消失阶条件，但所得高度上界过大。特别要避免把多项式本身非零误当成第四项。

## 其他路线的交叉核对

- [相邻幂次的复方向](gamma_ein_branches_zh.md)、[连续尺度的边界值](gamma_ein_sector_zh.md)和[逐次频率提取](gamma_ein_frequency_zh.md)解释了为什么辅助多项式可能在整个子空间上消失。[联合限制](gamma_ein_joint_zh.md)给出无需有理假设的例子。
- [集中到整数 1](gamma_ein_center_zh.md)和[多参数取值](gamma_ein_torus_zh.md)把候选等式变成整数系数条件。[圆周指数](gamma_ein_phase_zh.md)中，候选等式给出支撑限制，倒序对称性也能产生同样的限制。
- [增长次数的指数积分下界](gamma_ein_growing_zh.md)仍低于构造中必须排除的误差。[贝塞尔变分分数](gamma_bessel_report_zh.md)有另一种限制，分母增长过快。

## 全部坐标平移后的补充

[有理平移估计](gamma_ein_shifted_odd_zh.md)允许最后一个坐标也减去 \(r\)，上文的高度指数保持不变。另在[三元归一化模型](gamma_ein_toric_face_zh.md)中，等差幂次给出最低权部分的因子 \(UW-V^2\)，重数至少为 \(\lfloor s^{0.255}/(\log s)^2\rfloor+1\)。此处仅对所列三元参数作此断言。最低权部分未覆盖决定无穷远取值的全部系数。

## 分支乘积和移位

[边界条件的自由度](gamma_ein_edge_lift_zh.md)和[联合矩](gamma_ein_joint_jet_zh.md)说明截断同余留下很多解。[两个平方根分支](gamma_ein_branches_jet_zh.md)的共同二次因子引出[有理系数序列](gamma_ein_branch_coeff_zh.md)。若 \(\gamma=r\) 则 \(a_n(r)\sim-8/n\)，否则出现 \(\exp(\sqrt{n/2})/\sqrt n\) 量级的增长。[素数同余检验](verify_gamma_ein_branch.py)通过 3377 项。

[六个相邻项](gamma_ein_six_zh.md)的公共分母 \(D_n\) 满足[精确渐近](gamma_ein_six_sharp_zh.md)
\[
 \log D_n=n\log n+(3+\log 2)n+o(n).
\]
[局部检验](verify_gamma_ein_layers.py)通过 26797 项。[任意固定偏移](gamma_ein_offsets_zh.md)把同一公式推广到自然密度 1 的单个下标。[固定有理函数组合](gamma_ein_six_module_zh.md)显示非平凡的线性差分仍有阶乘尺度的公共分母。这些结果没有排除小的有向数值。

[七维系统的张量分析](gamma_ein_six_tensor_zh.md)与[固定有理式的高度](gamma_ein_six_ratio_zh.md)讨论了用非线性组合消去分母的限制。推导采用中性 Tannaka 对偶、两个二维块的射影像以及幺幂根基，仍需独立核查。[相邻比值检验](verify_gamma_ein_ratios.py)在 327 组数据上从六个相邻比值恢复了 \(J/H\)。该计算只检查这个特例。

## 变阶差分

对 \(k=\lfloor n^\beta\rfloor\)，\(0<\beta<1/2\)，[分母估计](gamma_ein_growing_shift_zh.md)给出差分约分后分母对数为 \(n\log n+(1+3\log2)n+o(n)\)，在自然密度 1 的下标上成立。[实误差分析](gamma_ein_growing_value_zh.md)给出从两侧逼近的有理根，其误差对数为 \(-(1+o(1))\sqrt{n/2}\)。[有理根的分母](gamma_ein_root_height_zh.md)在自然密度 1 的下标上仍为阶乘量级。[精确核对](verify_gamma_ein_roots.py)在 20 组样例上检验了斜率和射影比值的恢复。

## 临界范围

取 \(k\) 在 \(\sqrt n/4\) 附近，[临界计算](gamma_ein_critical_zh.md)得到有理逼近的误差量级 \(n^{-1/4}e^{-\sqrt n}\)。[步长二差分](gamma_ein_step_two_zh.md)将误差进一步降到 \(N^{-1/4}e^{-\sqrt{2N}}\)，其中 \(N=n-k,\ k=\sqrt{N/8}+O(1)\)。[分组参数下的分母](gamma_ein_step_two_height_zh.md)在密度 1 的下标上仍满足对数为 \(\Theta(n\log n)\)。[精确检验](verify_gamma_ein_step_rank.py)在修正递推中 \(H\) 的下标后，核对了 303 个幂级数系数和 24 组射影恢复。首项常数在初次检验后已修正因子 2。

## 相邻幂次提取系数

[未加权的构造](gamma_ein_trace_lattice_zh.md)和[数值检查](verify_gamma_ein_trace.py)给出两侧误差负对数为 \(\Theta(n/\log^2 n)\) 的逼近。[加入整数多项式](gamma_ein_filter_zh.md)后提升到 \(\Theta(n\log\log n/\log n)\)。[比较程序](verify_gamma_ein_filter.py)用整数计算权重，再用高精度实数检验误差。两种构造的显式分母对数均为 \(O(n)\)，尚不能推出无理性。

[非负权重的限制](gamma_ein_filter_limit_zh.md)给出更宽的中心窗口内至少一个下标的误差下界。它涵盖次数 \(O(n)\) 的非负多项式，允许不同分支在系数中相消。它不能排除精心选出的单个下标。

对于有符号权重，上文末节用辅助多项式处理 \(P(2)\ne0\) 的情形。[任意符号的估计](gamma_ein_filter_all_zh.md)还包括 \(P(2)=0\)，给出 \(bn/10\) 到 \(5bn\) 内至少一个未约分线性形式的下界。[两组最简分母的有理区间核验](certify_gamma_ein_filter.py)也已完成。

[未加权的模素数递推](gamma_ein_trace_prime_zh.md)给出最简分母与误差的同步下界。[计算检验](verify_gamma_ein_trace_prime.py)核对了四组分数。[转移矩阵子式](gamma_ein_trace_density_zh.md)进一步给出正比例下标的指数级下界。

[加权递推的稀疏性分析](gamma_ein_filter_sparse_zh.md)用行矩、Hankel 行列式和结式，推得一部分加权逼近即使约分也无法使整数线性形式趋零。该推导尚待独立复核。

## 绕数与取值

[绕原点延拓](gamma_ein_winding_zh.md)从 Fischler 与 Rivoal 的分量构造得到 \(\mathcal E\cap\overline{\mathbb Q}(e,\operatorname{Ein}(1))=\overline{\mathbb Q}[e,e^{-1},\operatorname{Ein}(1)]\) 的推导。

[多参数轨道](gamma_ein_value_orbit_zh.md)通过 Picard–Vessiot 限制满射把取值环中的分式判据推广到多个非零代数参数。

[两端的归一化条件](gamma_ein_boundary_orbit_zh.md)分别计算了保留原点和正无穷远条件的平移。在固定线性参数下，同时将各个 \(\operatorname{Ein}(\alpha_i x)\) 加上同一个常数，保留了指定有理函数域中每个非零元素的正实轴首项。

[原点的解析指标](gamma_ein_herblot_zh.md)给出不同次数的非零有理线性组合的阶乘指标 \(2/\min m_i\)，不足以直接应用 Herblot 的代数化判据。

[算术指标](gamma_ein_herblot_zh.md)也达到解析指标。加入指数坐标后，[低次数插值](gamma_ein_lowdegree_zh.md)和[按素数分块](gamma_ein_blockjet_zh.md)给出 \(2k\log D-O(k)\) 的局部对数范数和下界。[精确计算](verify_gamma_ein_blockjet.py)在五组矩阵上核对了 11833 个矩阵元的整性与下三角部分的模素数同余。

[纯指数插值](gamma_ein_expcost_zh.md)的局部对数范数和为 \(k\log D+O(k)\)。不同素数分别选取插值节点数可以控制重复节点引入的阶乘。

[一次形式的分母](gamma_ein_linearjet_zh.md)保留了辅助系数首项的代价。[常系数的最小整数倍](gamma_ein_scalar_cost_zh.md)证明其对数为 \(k\log(k/D)+O(k)\)。[整格计算](verify_gamma_ein_scalar_cost.py)核对了五组较小参数的整除式。

[固定指数多项式倍数](gamma_ein_fixed_cost_zh.md)用常系数微分算子投影到单个频率，再用分部积分，也得到 \(k\log(k/D)+O_A(k)\)。

[单参数多项式](gamma_ein_poly_cost_zh.md)与[多个整数频率](gamma_ein_multi_cost_zh.md)允许任意固定的非平凡 \(\operatorname{Ein}(jx)\) 多项式。下界证明通过差分反演把多段积分合成一个 Beta 积分。

[两尺度线性指数插值](gamma_ein_twoscale_cost_zh.md)与[同时允许二次指数](gamma_ein_gauss_cost_zh.md)比较了 \(2\operatorname{Ein}(x)-\operatorname{Ein}(x^2)\) 的最小整数倍。后者通过两层 Hermite 插值，次数为 \(O(\sqrt k)\) 时只需对数为 \(O(k)\) 的整数倍。尚缺同时控制辅助多项式系数和无穷远误差的论证。

[插值多项式的系数](gamma_ein_gauss_height_zh.md)可同时控制在对数 \(O(k\log k)\)。最小整数倍至少 \(\exp(k+o(k))\)，单独压低实轴尾项需要取值点至少与 \(k\) 同阶。

[可变倍数](gamma_ein_gauss_variable_zh.md)在高度较小时自身也必须在原点高阶消失。特定参数范围内，两个系数在指数坐标取零时都成为零多项式。

[二次指数插值的逐素数界](gamma_ein_gauss_prime_zh.md)把 \(\log C_*/k\) 的上下极限限制在 \(1+S/2\) 和 \(1+S\) 之间，其中 \(S=\sum_p\log p/(p(p-1))\)。

[整数节点的差分](gamma_ein_gauss_newton_zh.md)进一步给出下极限至少为 \(1+\sum_p(1-p^{-2})\log p/(p(p-1))\)。[有限整数检验](verify_gamma_ein_gauss_prime.py)检查了改进前的热算子下界。

[按素数幂增加指数坐标](gamma_ein_digit_interp_zh.md)可精确达到导数自身的最小公分母，代价是使用随 \(k\) 增加的幂次。

[平方和立方组合](gamma_ein_integral_interp_zh.md)本身具有整数导数。配合素数幂坐标，插值倍数为 1。小参数下只用两个指数坐标的倍数见[整格计算](verify_gamma_ein_integral_interp.py)。

[平方与立方的共同衰减因子](gamma_ein_23_zh.md)给出三类有理系数的两侧误差。[递推的二次乘积](gamma_ein_23_height_zh.md)用[十二阶行列式](verify_gamma_ein_23_rank.py)恢复阶乘比，推导最简分母在密度 1 的下标上仍为阶乘量级。

[三维平移](gamma_ein_23_translate_zh.md)与[辅助多项式控制约分量](gamma_ein_23_gcd_zh.md)给出更精确的推导。在自然密度 1 的下标上，平方立方逼近的最简分母对数为 \((1/6+o(1))m\log m\)。张量论证尚需独立复核。

[固定互素幂次](gamma_ein_ab_gcd_zh.md)将分母对数的主项推广为 \((1/a-1/b)m\log m\)。该推导不含变参数一致性。

[奇数阶的群计算](gamma_ein_ab_group_zh.md)和[一致性估计](gamma_ein_ab_uniform_zh.md)尝试把主项扩展到奇数 \(b\) 满足 \(b\log b=o(\log\log N)\) 的范围，仍需独立审查。

[零点模式](gamma_ein_ab_patterns_zh.md)与[按比例取方程](gamma_ein_ab_cut_zh.md)把一致范围扩展到奇数 \(b\) 满足 \(b\log b=o(\log N)\)，沿用前述群计算的假设。

[对数尺度的行列式抽样](gamma_ein_trace_sample_zh.md)与[多区间素数估计](gamma_ein_trace_bands_zh.md)给出未加权时最简分母对数的平均下界 \((1-e^{-c}-o(1))n\)。

[实递推的零项与独立抽样](gamma_ein_trace_realrank_zh.md)将前一项平均估计加强到窗口内除去比例趋零的下标，且下界同时适用于 \(\log|q_M\gamma-p_M|\)。

[加权递推的独立行](gamma_ein_filter_rank_zh.md)和[行列式抽样](gamma_ein_filter_sample_zh.md)推得最简分母对数的平均下界为 \((1-1/\sqrt2-o(1))n\)。[加权行检验](verify_gamma_ein_filter_rank.py)和[未加权素数区间检验](verify_gamma_ein_trace_bands.py)分别检查了递推与整除关系。

[加权逆函数的分离估计](gamma_ein_filter_inverse_zh.md)与[大多数下标的下界](gamma_ein_filter_typical_zh.md)给出在宽窗口内除去比例趋零的下标后，\(\log|q_j\gamma-p_j|\) 至少为 \((1-1/\sqrt2-\epsilon)n\) 的推导。

[指数分量的常值判据](gamma_ein_fixedfield_zh.md)在多项式环上分别等价于无理性和超越性。在分式域中必须额外考虑 \(G=\alpha\gamma+\beta\) 的可能。

[非零绕数](gamma_ein_fixed_winding_zh.md)在实代数系数分式域上没有非常数元素变成常值。使用 Schanuel 命题可进一步限制复代数系数下的例外。

[两种绕数的共同常值](gamma_ein_double_winding_zh.md)在任意多个不同正代数端点上都只来自代数数。证明通过两条曲线的逐阶相减提取 Vandermonde 平移。

[高阶对数矩的共同常值](gamma_ein_moment_winding_zh.md)允许多个端点和最高 \(d\) 阶矩。若同一个有理式在 \(d+1\) 个不同绕数上的像都是常值，它就是代数数。

[单个绕数的素数端点](gamma_ein_prime_winding_zh.md)在 Schanuel 命题下，移除至多一个素数后，把零绕数下可能的常值精确归结到参数 1。

[同一素数的多级端点](gamma_ein_power_invariant_zh.md)在有理假设下，把额外常值分式的存在归结到 Gompertz 型数值和 \(\log p\) 的线性关系。\(p=2\) 时还要考虑指定二次项。

[端点 1 的二阶矩](gamma_ein_two_moments_zh.md)把三个绕数降至两个不同且不相反的绕数。对多项式允许相反绕数，对分式给出相反绕数的直线束例外。在有理假设下，零绕数常值多项式环严格大于 \(\mathbb Q[G]\) 当且仅当 \(\pi^2\in\mathbb Q(G)\)。[符号核验](verify_gamma_ein_two_moments.py)只验证各项代数公式。

[在 1 附近作混合除法](gamma_ein_local_den_zh.md)得到 \(e^x\log(1+x)/x\) 前 \(N\) 项的精确公分母 \((N-1)!\operatorname{rad}(N)2^{-\mathbf 1_{4\mid N}}\)。[整数核验](verify_gamma_ein_local_den.py)覆盖至 1200 阶。

[局部公分母的最小值](gamma_ein_local_optimal_zh.md)允许任取本原整数多项式对，次数至多 \(d\)。前 \(N+1\) 项公分母的对数最小为 \((N-4d)_+\log N+O(N)\)。在 \(d=\lfloor N/4\rfloor\) 附近达到指数级公分母仍需要超指数级系数高度。见[局部构造](verify_gamma_ein_local_optimal.py)和[矩阵检查](verify_gamma_ein_local_matrix.py)。

[导数整除和积分](gamma_ein_integral_image_zh.md)给出积分坐标的局部构造。[高阶消失](gamma_ein_integral_high_zh.md)将可实现的坐标改进至 \(L^2\mathbb Z^2\)，其中 \(L=\operatorname{lcm}(1,\ldots,d)\)。[坐标检查](verify_gamma_ein_integral_image.py)验证单独指定两个方向。

[Hessami Pilehrood 逼近的分母](gamma_ein_hp_den_zh.md)从论文 (21) 的递推和调和数恒等式推出，在 \([N,2N]\) 中最多 \(O_\varepsilon(\log N)\) 个下标不满足最简分母 \(b_n\ge\exp((1-\varepsilon)n)\)。[同余检查](verify_gamma_ein_hp.py)至 1000 阶。剩余例外能否给出无理性还不清楚。

[积分坐标格](gamma_ein_integral_index_zh.md)给出实现给定有理方向的最小倍数，已用[373 个局部计算](verify_gamma_ein_integral_index.py)核验所述大素数条件。[辅助多项式的高度](gamma_ein_integral_height_zh.md)进一步给出实现这些坐标所需的代价。

[全部下标的分母估计](gamma_ein_hp_uniform_zh.md)将上述对数级例外进一步消去。推导使用反向的阶乘权重 \(i!\)、不规则奇点处的秩估计和整数行列式，得到任意 \(c<1/4\) 下 \(\log b_n\ge c n\log n\) 对充分大的 \(n\) 成立。五个数值的最短整数关系主项为 \(1/4\)。[逐项核验](verify_gamma_ein_hp_uniform.py)检查八组参数。结论尚需独立复核。

[两个积分的最短关系](gamma_ein_hp_gap_zh.md)取 \(\rho_n\) 为 \(1,p_n-\gamma q_n,n^2(p_{n-1}-\gamma q_{n-1})+1\) 的最短非零整数关系高度。研究推导给出 \(\limsup \log\rho_n/(n\log n)\) 在有理假设下恰为 \(1/2\)，无理时为 \(2\)。前者还可保证在每个充分大的 \([N,7N]\) 上接近该上界。[递推与留数核对](verify_gamma_ein_hp_gap.py)至 100 阶。

[正权重的限制](gamma_ein_hp_positive_zh.md)及[带权 Mellin 积分](gamma_ein_hp_mellin_zh.md)给出一类误差下界。[数值核对](verify_gamma_ein_hp_mellin.py)涵盖 25 个权重，其中包括高于节点数的次数。

[归一化坐标的整数实现](gamma_ein_hp_lift_zh.md)通过增加两个次数、另行调整完整积分，再沿积分核中的整数方向舍入，把原本很大的系数降到 \(O(n^3)\)。[整数检查](verify_gamma_ein_hp_lift.py)覆盖 24 组。

[阶乘倍数的分离](gamma_ein_factorial_tail_zh.md)对 \(e\) 和 \(e\operatorname{Ein}(1)\) 的尾项系统构造辅助行。它给出有理假设下 \(G\) 的阶乘倍数到整数的指数下界，并无条件限制上述积分可连续消去的负整数节点数为 \(O(n/\log n)\)，存在同量级构造。[精确核验](verify_gamma_ein_factorial_tail.py)检查了四组尾项系统和插值。

[统一次数与高度](gamma_ein_hp_degree_zh.md)将完整积分的有理坐标与交错阶乘相结合。对固定整数方向 \(a,b\) 且 \(b\ne0\)，在全部 \(2\le d\le 2n\) 上推得 \(\log M(n,d)=(2n-d)\log n+O_{a,b}(n)\)。[各次数核对](verify_gamma_ein_hp_degree.py)检查 103 组次数与节点，归一化整数构造也已扩展至 \(2n\) 次。

[相邻最短关系](gamma_ein_hp_transition_zh.md)给出向前的整数传送公式，将临界子列中的多项式损失从 \(n^3\) 降到 \(n\) 量级。[精确阈值计算](verify_gamma_ein_hp_threshold.py)中，候选 \(5772156649/10^{10}\) 从 \(n=2\) 开始首次违反 \(K_n(c)<n^{-3}\) 的下标为 8938。初版的相邻下标错误已经修正。

[变化有理候选的区间估计](gamma_ein_hp_window_zh.md)与[齐次投影](gamma_ein_hp_projection_zh.md)处理 \(\log b=o(N\log N)\) 的情形。借助 Fischler–Rivoal 命题 3，区间可取 \([N,7N]\)。若候选与 \(\gamma\) 已有至少 \(e^{-(4-\eta)\sqrt N}\) 的距离，可以从区间中恢复距离的多项式精度下界。对任意这样的候选包括等于 \(\gamma\) 的可能，区间内某个 \(n\) 有 \(K_n(c)\ge n^{-O(1)}e^{-4\sqrt n}\)，仍与有理假设的上界相容。

[不指定候选分数的判据](gamma_ein_hp_candidate_free_zh.md)将问题写成 \(B_N^3 L_N\ge1\) 是否在无穷多个完全平方数 \(N\) 上成立。变量只由整数递推、分母和整数格定义。[有限枚举](verify_gamma_ein_hp_candidate_free.py)复核了前六个平方区间。尚无无穷多次成立的独立证明。
[阶乘尾项投影与分母判据](gamma_tail_projection_zh.md)用外幂的最低阶比较处理变化的截断位置。若 \(\gamma\) 有理，\(G\) 的误差至多 \(q^{-2}\) 且 \(q\le(n!)^A\) 的有理逼近须满足 \(\gcd(q,n!)\le(n!)^{1/2+o(1)}\)。目前未找到违反这一限制的无穷序列。文末证明能满足相应充分条件的实数集合为零测集。
[阶乘倍数的连分数判据](gamma_scaled_cf_zh.md)取增长的齐次次数。若 \(\gamma\) 有理，则 \(q\le(n!)^A\) 时 \(q\|qn!G\|\ge\exp(-O_A(n(\log n)^{2/3}))\)，常数也可依赖假定的 \(\gamma\)。[区间核验](verify_gamma_scaled_cf.py)检查了 129809 个后继部分商。尚未构造出与条件下界矛盾的无穷子列。
[多行选取](gamma_ein_many_zh.md)用逐次极小值控制被选行的高度之和，用行列式的零点阶数控制总求导次数。指数积分直接逼近下界的内层指数从 \(O(X^{3/4}(\log X)^{1/4})\) 降至 \(O(X^{2/3}(\log X)^{1/3})\)，其中 \(X=\log x\)。逐项绝对值估计与每行阶乘代价仍然不能同时达到直接误差的尺度。
[对数曲线的接触阶](gamma_ein_log_contact_zh.md)与[多阶分离](gamma_ein_log_layers_zh.md)把指数积分在复圆盘上的小值转成多个对数曲线导数的小值。[无条件下界](gamma_ein_log_unconditional_zh.md)通过有界分母算子与循环矩阵给出所需次数。[代数中心](gamma_ein_log_algebraic_zh.md)在次数首项上给出代数次数倍的代价。对数有理平移保持这一首项。尚未证明真实中心的代价超过有理中心。
[同时平移](gamma_ein_log_shifts_zh.md)表明达到最低次数的小值族在给定非零代数平移后不能继续有指数小值。[原点反例](gamma_ein_log_counter_zh.md)说明只保留模整数信息会丢失关键条件。[Gamma 平均](gamma_ein_gamma_mean_zh.md)及[混合矩恢复](gamma_ein_mixed_recovery_zh.md)给出求值次序与平移的代价。

[固定幂次的分母](gamma_ein_hp_all_a_zh.md)、[短区间差商](gamma_ein_hp_sparse_zh.md)及[相位计数](gamma_ein_hp_phase_zh.md)合起来，对 Hessami Pilehrood 两位作者的任意固定整数幂次 \(a\ge3\)，在 \(n\le X\) 的下标中，除 \(O_{a,\epsilon}(X^\epsilon)\) 个例外外，既约分子分母构成的线性形式绝对值至少为 \(\exp((1/(2a)-o(1))n\log n)\)。[分母检查](verify_gamma_ein_hp_all_a.py)和[转移检查](verify_gamma_ein_hp_sparse.py)只覆盖有限恒等式，未独立验证相位证明。

[三次幂生成函数](gamma_ein_hp_gauss_zh.md)给出 \(\sum (8n+5) E_n=-3\) 及多项式权重分类。[衰减解平面](gamma_ein_hp_plane_zh.md)给出初始向量的精确线性条件。[区间核验](verify_gamma_ein_hp_plane.py)比较三列直接级数和递推值，在 16 个下标上核对尾项，并检查了 81 个有限和。未证明交线没有非零有理点。
## 张量递推的局部与实数条件

[整数格](gamma_ein_hp_saturation_zh.md)和[两个幂次的组合](gamma_ein_hp_tensor_zh.md)完全消去 \(H_n\) 的分母。由此得到只用整数定义的最短向量系数 \(q_n^*\)。若 \(\gamma=a/b\) 既约，则最终 \(q_n^*=b\)，若 \(\gamma\) 无理则 \(q_n^*\to\infty\)。[差分不可约性](gamma_ein_hp_tensor_orbit_zh.md)只排除有理函数给出的不变方向。[素数幂平移](gamma_ein_hp_tensor_mod_zh.md)与[可变递推反例](gamma_ein_hp_tensor_deform_zh.md)说明这些局部公式不能单独排除固定最短方向。

在精确递推上，[连续延拓分类](gamma_ein_hp_tensor_continuous_zh.md)得到二维初始空间，[对称幂](gamma_ein_hp_tensor_symmetric_zh.md)和[全部幂次](gamma_ein_hp_tensor_periods_zh.md)恢复了 \(\log(1/\Gamma(1-t))\) 的系数。[统一公分母](gamma_ein_hp_tensor_poles_zh.md)进一步只保留前两层。此时实数端归一化极限生成 \(\mathbb Q[\gamma]\)。[990 组模平方检查](verify_gamma_ein_hp_tensor_poles.py)核验了缩放矩阵。缺口仍在于证明实数端零值的保持性。
[参数扭曲](gamma_ein_hp_tensor_twist_zh.md)和[可变幂次](gamma_ein_hp_growing_power_zh.md)显示仅靠素数端同余可人为指定中心，[端点检查](verify_gamma_hp_endpoint.py)覆盖 106 组。进一步的[相邻鞍点估计](gamma_ein_hp_optimal_zh.md)给出 \(a\sim0.647918\log n\) 附近的误差常数约 4.419，[八个数值样本](verify_gamma_hp_optimal.py)检验了带曲率修正的主项。[随机系数下的约分估计](gamma_ein_hp_random_zh.md)给出相邻幂次张量组合的公因数极限分布。仍缺能在保持误差和非零性的同时压低既约分母的特殊组合。
[三阶数夹逼及 Farey 判据](gamma_ein_hp_optimal_zh.md)把每个足够大下标的误差分散在三个相位，得到严格双侧有理区间。区间外有理数的最优代价与区间内最小分母的倒数相差至多两倍区间宽度的平方根。[有限样本](verify_gamma_hp_bracket.py)用整数交叉乘法验证最小性，不能据此推断最小分母无界。
[高阶差分](gamma_ein_hp_tensor_high_zh.md)可从素数幂同余中分离 \(K^m\)，[196 组计算](verify_gamma_hp_high.py)验证有限样本。[生成函数](gamma_ein_hp_tensor_mellin_zh.md)与[三阶方程](gamma_ein_hp_tensor_sl3_zh.md)给出不同正代数尺度的独立性推导。有限点上的共同平移能改变消去对数的近似式。[极限反例](gamma_ein_hp_tensor_transport_zh.md)显示同一实数的两种指数精度表示仍可有不同平移结果，并分析了所用系数高度。[1200 组递推检查](verify_gamma_hp_transport.py)验证了行列式及整除性。
[三个尺度的单点构造](gamma_ein_hp_tensor_digits_zh.md)给出一族小次数反例，并用数域范数估计了实数端的最小频率间距。[复邻域上的分离](gamma_ein_hp_tensor_interval_zh.md)用该间距证明辅助多项式的局部二范数下界，允许次数增长至 \(d^2 s\max(d,s)=o(R)\)。仍需从有理性假设推出与局部下界矛盾的上界。
[平均消失阶](gamma_ein_hp_tensor_mean_zh.md)随系数域从 \(4d/5\) 变到 \(7d/5\) 再到至少 \((\binom{d+4}4-1)/2\)。[极限曲线行列式](gamma_ein_hp_tensor_cost_zh.md)与[逐阶分析](gamma_ein_hp_tensor_layers_zh.md)给出有限处代价，[统一公式](gamma_ein_hp_tensor_uniform_cost_zh.md)进一步得到 \(B_k=\log k!-\frac k3\log^+(k/d)+O(k)\)。[21 个有限域样本](verify_gamma_hp_tensor_cost.py)检验了行列式恒等式，未验证渐近证明。
[复数端与有限处](gamma_ein_hp_tensor_balance_zh.md)在 \(k\asymp d^4\) 时对数主项相等，按所有层求和时由乘积公式严格相等。
[Kalisch 等人推广猜想中的具体轨迹](gamma_cmf_112_zh.md)给出完整向量和投影比值的不同极限，[100 个下标](verify_gamma_cmf_112.py)经矩阵和独立求和两种方式检查。[有符号误差](gamma_cmf_112_error_zh.md)渐近于 \(2\pi e^{-4\sqrt n}\)，但[既约分母](gamma_cmf_112_height_zh.md)对数至少为 \((1/6-o(1))n\log n\)。
[有理投影](gamma_cmf_112_gauge_zh.md)给出 \((1,1,2)\) 下参数的双侧逼近，[有限样本](verify_gamma_cmf_112_gauge.py)检验三个投影。更一般的[投影比值](gamma_cmf_ratio_zh.md)在严格正整数下参数、最小值重数 \(k\ge2\) 时收敛，[60 组矩阵检验](verify_gamma_cmf_ratio.py)覆盖秩 3 至 7。[尾项分母](gamma_cmf_tail_zh.md)与[重根分母](gamma_cmf_repeated_zh.md)分别给出 \(\log b_n/(n\log n)\) 下极限至少 \(1/r\) 和 \(1/(2r)\)，[尾项检查](verify_gamma_cmf_tail.py)覆盖 100 组。[一般误差](gamma_cmf_saddle_zh.md)及[稀疏例外](gamma_cmf_sparse_zh.md)给出 \(k=2\) 时整数线性形式的绝对值趋于无穷，\(k\ge3\) 时最多留下 \(O_\epsilon(X^\epsilon)\) 个例外，[鞍点样本](verify_gamma_cmf_saddle.py)用十组数值核对。推导仍需独立复核。
[主和与尾项的联合估计](gamma_cmf_joint_zh.md)将上述下界改进为 \(\log b_n\ge(\max(N,2g)/(2r)-o(n))\log n\)，其中 \(g=A_2-A_1,\ N=\min B_i+A_2\)。[2160 组移位检查](verify_gamma_cmf_joint.py)核对了端点和导数。
[短区间的条件下界](gamma_scaled_short_zh.md)给出有理性假设下 \(\|n!G\|\ge e^{-(3+o(1))n}\) 和 \(\|h_n n!G\|\ge e^{-(2+o(1))n}\)，其中 \(h_n=\operatorname{den}(H_n),\ G=eE_1(1)\)。[数值检验](verify_gamma_scaled_short.py)覆盖 \(1\le n\le400\)。
[旋转后的阶乘余数](gamma_rotated_carry_zh.md)把无理性等价为两个整数级数中至少一个以单位圆为自然边界。[常值段](gamma_rotated_blocks_zh.md)和[固定周期段](gamma_rotated_periodic_zh.md)的长度界来自指数多项式的 Hermite 行列式。[800 项认证](verify_gamma_rotated_carry.py)得到两个 400 阶满秩 Hankel 矩阵。尚无无界秩证明。
[旋转实部的密度](gamma_rotated_density_zh.md)在有理情形为正，[区间频率](gamma_rotated_metric_zh.md)对几乎所有替换参数约为对数级。[阶乘步长积分](gamma_trace_step_zh.md)将固定 \(t\) 的收敛条件等价为 \(t!\gamma\in\mathbb Z\)。这些推导尚不能判定实际的 \(\gamma\)。
[固定窗口的三次命中](gamma_floor_density_zh.md)通过两个多项式的根分离证明，若 \(\alpha\) 无理，\(\|(\lfloor e n!\rfloor-1)\alpha\|<e^{-n}\) 在任一固定长度的窗口中最终至多出现两次。[前 2000 项](verify_gamma_floor.py)在 \(\alpha=\gamma\) 时未命中。
在实际的 \(\gamma\) 上，[结式估计](gamma_floor_density_zh.md)和[有理逼近证书](verify_gamma_floor_global.py)结合前缀计算，给出任意连续 21 个正整数中至多两次命中。该界允许大分母有理数。
[高阶导数](gamma_cmf_hidden_zh.md)将完整向量的限制推广至 \(2\le k<r\)，奇数重数时联合两个相邻导数控制交错项。[五阶与六阶计算](verify_gamma_cmf_hidden.py)中小下标可能严重偏离渐近式。
[最大下参数处的两个投影](gamma_cmf_outer_zh.md)在四阶给出 \(eE_1(1)\)，在五阶给出 \(\gamma\)。[整数逆推](verify_gamma_cmf_g.py)得到五阶 \(n=800\) 的既约分母为 5829 位。
[四组多项式的分母推导](gamma_cmf_outer_height_zh.md)给出五阶第二投影的 \(\liminf \log b_n/(n\log n)\ge1/10\)。[两种方法的精确检验](verify_gamma_cmf_outer_height.py)在前 80 项核对了四个坐标。
[五阶误差的振荡](gamma_cmf_outer_phase_zh.md)给出主尺度 \(e^{-9(16n^2)^{1/3}/2}\) 与稀疏例外估计。[相位检验](verify_gamma_outer_phase.py)比较有限和、精确鞍点和简化正弦主项。
[重复取值插值](gamma_ein_repeated_value_zh.md)将第十次原点平移后的必要条件从中间 13 个变量的理想加强到其 \(\lfloor\eta X^{0.002}\rfloor\) 次幂，保留末变量的全部次数。尚缺违反这一必要条件的低高度构造。
在 \(\log H=o(R), R=X^{0.002}\) 时上述理想幂结论对固定有理平移无条件成立，常数可以变小。单独考虑[边界 Taylor 条件](gamma_ein_local_height_zh.md)，非零偏移时最小对数高度量级为 \(R\)。仍需同时满足原点的方程。

[原点方程的对偶逼近](gamma_ein_dual_torus_zh.md)将边界上的最小系数高度与模 1 逼近距离比较。[多方向高阶偏导](gamma_ein_joint_partial_zh.md)利用截断和补回同时处理混合导数，[1044 项精确检验](verify_gamma_joint_partial.py)核对了恒等式和模素数公式。[最低权部分的指数跨度](gamma_ein_face_width_zh.md)排除了一类预选支撑。
[按单项式取不同的偏导阶数](gamma_ein_support_budget_zh.md)得到每个后缀指数和的乘积下界。交换末端两个变量的构造对任意固定有理平移都能满足这些下界。
[实指数模型的整数根重数](gamma_ein_rate_root_zh.md)在候选成立时给出 \(s^{0.51-o(1)}\) 的重数下界。对每个有理候选都能强制给全部系数加上 \(\lfloor s^{0.51}\rfloor\) 重根，仍满足原点条件与相同量级的高度上界。
[除去重根的代价](gamma_ein_division_zh.md)给出上述构造的商的对数高度为 \((0.49+o(1))s^{0.51}\log s\)，超过半平面小值估计允许的范围。
[平方自由数上的圆分重数估计](gamma_ein_cyclotomic_energy_zh.md)将首个非零归一化 Taylor 系数的对数确定为 \((a+o(1))m\log s\)。[整数验算](verify_gamma_cyclotomic_energy.py)覆盖 92 个判别式、158 条边、160 个导数范数。
[沿单位圆小弧取值](gamma_ein_swept_arc_zh.md)用微小的指数扰动得到一个模型，其最小对数高度介于 \(c s^{0.02}\) 和 \(C s^{0.02}\log s\)。该结论对全部固定有理平移成立。
[最小能量的定量估计](gamma_ein_cyclotomic_quant_zh.md)将经过 1 的圆弧所给重数下界提高到 \(T\log\log s/\log s\)。
[不等次数的行列式](gamma_hp_unequal_zh.md)给出有理假设下的小关系中 \(|y|\ge(n!)^{1/6-o(1)}\)，将长区间倍数降到 \(9/2\) 以上。[八组精确检验](verify_gamma_hp_unequal.py)核对了移位公式、秩及整除性。
[三维尾项的线性形式](gamma_hp_tail_linear_zh.md)进一步将最短关系变化的区间倍数降至 \(15/4\) 以上，不需要 \(X_c\) 的无理性指数。[25 组精确检验](verify_gamma_hp_tail_linear.py)核对了系数、消失阶及行秩。
[积分递推的边界矩](gamma_hp_square_moments_zh.md)等于指数级数截断的二次式，[有限核验](verify_gamma_hp_square_moments.py)覆盖九阶矩。[双侧夹逼](gamma_hp_bracket_zh.md)从第 3 项起严格单调，[400 项核验](verify_gamma_hp_bracket.py)检验了端点公式。
[仅用 e 的矩阵夹逼](gamma_hp_moment_min_zh.md)通过平方多项式给出两列 \(\mathbb Q(e)\) 中的端点。间距为 \(\exp(-\Theta((\log d)^2))\)，[区间检验](verify_gamma_hp_moment_min.py)核对了 7 组次数。
[清分母的代价](gamma_hp_moment_integer_zh.md)表明非负整数多项式权产生很大的正尾项。[一组有理线性不等式](gamma_hp_positive_pair_zh.md)同时确定 \(e,\gamma\)，[有理多边形检验](verify_gamma_hp_positive_pair.py)不输入这两个常数的数值。
[实半轴正性的收缩估计](gamma_hp_positive_rate_zh.md)给出幂次上界。[用整数支撑加强约束](gamma_hp_discrete_zh.md)后，两个坐标同时有内外界，精度为 \(\exp(-\Theta(\log^2 d))\)。[精确核对](verify_gamma_hp_discrete.py)覆盖 0 至 1000 阶下降阶乘。
[消去 e 后的整数线性形式](gamma_hp_lift_zh.md)给出将已知正线性式表示为多项式加权和的充分条件及相应下界。[有理算术验证](verify_gamma_hp_lift.py)核对了三个初始向量和 495 个高阶向量。
[固定次数的最优有理端点](gamma_hp_opt_zh.md)证明存在两类有限证书。[精确线性规划](verify_gamma_hp_opt.py)验证了次数 4 至 14 及 16、18、20 的端点。
[端点严格改进](gamma_hp_strict_zh.md)表明对充分大的次数，两端至多四次内必严格改善，五次内的改进量至少为 \(\exp(-C\log^2 d\log\log d)\)。
[有限节点与分母高度](gamma_hp_node_height_zh.md)通过非负多项式的统一比较，推导两个最优端点的既约分母至多为 \(\exp(O(d\log d))\)。
[共同方向的素数赋值](gamma_hp_convex_zh.md)用公因子的逐素数上限给出凸性估计，将区间倍数改进至 \(25/7\) 以上。[整数核验](verify_gamma_hp_convex.py)覆盖 180 个格及 2160 组方向。
[三列原点消失阶](gamma_hp_three_zh.md)由导数插值给出 \(3m+2\) 的准确界。[对数匹配代价](gamma_hp_log_cost_zh.md)为 \(r!\exp(O(r))\)。[核验程序](verify_gamma_hp_three.py)核对了 42 组矩阵和 40 组对数构造。
[临界次数](gamma_hp_critical_zh.md)给出三列多项式恒等关系基的两个次数 \(\lfloor n/2\rfloor,\lceil n/2\rceil\)。[有理证书](verify_gamma_hp_critical.py)验证极限下界大于 0.03。[取值秩计算](verify_gamma_hp_special.py)在 12 组有限样本中核对了约化后的基。
[临界矩阵的素数分块](gamma_hp_critical_prime_zh.md)给出所有固定有理参数的次数结论，[素数核验](verify_gamma_hp_prime.py)覆盖 64 组。[取值格的指数](gamma_hp_eval_index_zh.md)在略高于临界次数时为 \((n!)^{o(1)}\)，[整数核验](verify_gamma_hp_eval_index.py)覆盖 63 组。
[实系数提升](gamma_hp_real_lift_zh.md)将实数解的阶乘范数控制在 \(\|b\|e^{O(n)}/(n/2)!\) 以内。[留数检验](verify_gamma_hp_real_lift.py)精确核对了 650 个系数公式。
[两列坐标](gamma_hp_coordinates_zh.md)将实系数提升的范数与取值格最短方向作比较。
[取值时方向重合的对照例](gamma_hp_rank_model_zh.md)同时保留临界次数、实数范数、取值格指数为 1 和 \(1/4\) 指数的最短关系。[精确计算](verify_gamma_hp_rank_model.py)核验了 50 组。
[同时逼近](gamma_hp_adelic_zh.md)将实数端误差与交错阶乘的局部同余联系起来。[变化候选的区间](gamma_hp_uniform_window_zh.md)去掉了候选与欧拉常数间距的假设。
[平移参数与差分系统](gamma_hp_krylov_zh.md)给出原点消失阶限制，[三列取值的最短关系](gamma_hp_half_zh.md)据此推导指数极限 \(1/2\)。[12 组精确检验](verify_gamma_hp_half.py)核对递推与秩。此推导需要独立复核。
[三列不同次数](gamma_hp_half_weight_zh.md)给出加权关系下界。[在原点和无穷远同时取值](gamma_hp_two_ends_zh.md)将区间倍数改进到每个固定 \(\lambda>1\)。[扩大高度范围](gamma_hp_product_zh.md)给出实数端与各素数的乘积估计。[两端检验](verify_gamma_hp_two_ends.py)和[负次项检验](verify_gamma_hp_product.py)各覆盖 12 组。
[归一化乘积的下一项](gamma_hp_product_gap_zh.md)给出 \(-11/32\)，[区间核验](verify_gamma_hp_green.py)覆盖 2048 项。[相邻方向的二次型](gamma_hp_quadratic_zh.md)将乘积沿一族 Pell 解降到 \(1/n\)。[整数与区间核验](verify_gamma_hp_quadratic.py)在 \(n=98022625\) 得到 \(nZ_n\approx0.03514822552\)。
[两个比值的统一下界](gamma_hp_riccati_zh.md)通过[变化次数的二次辅助式](gamma_hp_riccati_growing_zh.md)覆盖分母至 \(\exp(n^\eta)\) 的范围。[精确核验](verify_gamma_hp_riccati.py)覆盖 75 阶形式展开与 46 个行列式。
[短区间内的有理组合](gamma_hp_small_windows_zh.md)在 \(n^\sigma\) 宽度、\(\exp(n^\sigma)\) 高度以内保持误差指数 \(-4\sqrt n+o(\sqrt n)\)。
[增长的参数次数](gamma_hp_rate_zh.md)把变化区间缩至 \(O(N/(\log N)^{1/3})\)，允许候选分母至 \(e^{O(N)}\)。

[方向参数与模素数次数](gamma_hp_direction_zh.md)将[短区间分数](gamma_hp_small_windows_zh.md)的既约分母下界提高到 \((n!)^{1/2-o(1)}\)。

[仿射参数与约分](gamma_hp_affine_zh.md)结合[阶乘公因子](gamma_hp_smooth_zh.md)，进一步推导出[短区间分数](gamma_hp_small_windows_zh.md)的既约分母为 \((n!)^{1+o(1)}\)。这是待独立复核的研究推导。

对长度 \(o(n)\) 和权重 \((n!)^{o(1)}\)，若出现无穷多次误差 \(\le(n!)^{-\epsilon}\)，[加权估计](gamma_hp_small_windows_zh.md)可推出无理性。[下标间距](gamma_hp_sparse_zh.md)表明这类下标的自然密度为零，尚未证明存在无穷多个。

[指数级判据](gamma_hp_exp_threshold_zh.md)对长度 \(O(n/\log n)\)、整数权重至多 \(e^{O(n)}\) 的组合，只需要误差在子列上达到 \(\exp(-\omega(n))\) 即可推出无理性。原分数的误差仍为 \(\exp(-(4+o(1))\sqrt n)\)。

[纯有理递推检验](gamma_hp_integer_test_zh.md)把指数级条件改写成连分数问题。分母上限 \(2^n\) 的八组样本未观察到异常增长。

[有理中心张量公式](gamma_tensor_rational_jets_zh.md)保留一阶自由度。[两个尺度](gamma_tensor_two_scales_zh.md)和[二进尺度](gamma_tensor_binary_scales_zh.md)用正性给出有理夹逼。[整数矩扰动](gamma_tensor_phase_zh.md)结合[几何节点插值](gamma_tensor_phase_sharp_zh.md)，推导出二进尺度下单侧 Laurent 多项式最优积分误差为 \(\exp(-(\pi^2/3+o(1))n/k)\)，其中 \(n=2^k\)。有理舍入后仍受大素数分母限制。

[整数加权](gamma_tensor_weighted_zh.md)消去了调和数项。对以 \(3/2\) 为中心的截断及指定的次数序列，[三进赋值与积分余项](gamma_tensor_weighted_gap_zh.md)给出最终分母乘误差趋于无穷。

[改变有理中心](gamma_tensor_weighted_centers_zh.md)用两端指数矩估计和中心分子的素因子，将上述限制推广到任意固定有理中心 \(c>1\) 及相应指定的次数序列。

[配平两个形状参数](gamma_tensor_balanced_zh.md)给出在 1 展开的有理分数 \(A_d\)，推导了误差指数和最终符号。尚缺足够强的既约分母上界。

[平移与典型分母](gamma_tensor_balanced_typical_zh.md)对一族保持调和消去的平移证明了几乎全部参数的分母对数为 \((1+o(1))kd\log(n/d)\)。六组规模的 4038 个有限参数中没有发现分母小于 \(2^{10d}\) 的例子。

[混合差分输出格](gamma_tensor_mixed_lattice_zh.md)与[小整数关系](gamma_tensor_mixed_short_zh.md)给出[整数权重判据](gamma_tensor_mixed_criterion_zh.md)。[多个截断](gamma_tensor_mixed_block_zh.md)可推广到[增长的联立系统](gamma_tensor_mixed_growing_zh.md)。[公共乘数下界](gamma_tensor_mixed_factor_zh.md)和[长度界](gamma_tensor_mixed_cutoff_zh.md)将不加乘数时整数解的长度阈值定位在 \(k^2+O(k)\)。该限制对所有固定有理候选均成立，尚未区分实际的欧拉常数。

[临界长度的权重](gamma_tensor_mixed_critical_height_zh.md)以 \(d\sim 2^{k/3}\) 给出条件分离。固定 \(p/q=\gamma\) 时权重至多 \(\exp(O(k^4))\)，其他固定有理数则需 \(\exp(\Omega(2^{k/3}))\)。

[单截断的多项式权重判据](gamma_tensor_mixed_polynomial_zh.md)使用逐因子改变形状的路径，把有理性假设下的整数修正权重一范数降至 \(O(n^4)\)，其余固定有理候选仍需 \(\exp(\Omega(n^{1/3}))\)。

[一阶终点与窄网格](gamma_tensor_mixed_strip_zh.md)把单截断判据写成 \(O(k^2)\) 个整数变量。取 \(n=2^k,\ d\sim k\)，若 \(p/q=\gamma\) 则最小一范数至多 \(O(2^k k^2)\)，其他固定有理候选的最小一范数对数为 \((\log 2)k^2/2-2k\log k+O(k)\)。

[整数组合的同余条件](gamma_tensor_strip_moduli_zh.md)要求在对数约为 \((\log2)k^3\) 的全模数上找到短解，去掉几乎任意一个下标的相应因子后，所有候选都允许短解。[二进分组与有限差分](gamma_tensor_strip_dyadic_zh.md)把另一版本的目标分数计算降至关于 \(k\) 的多项式时间。

[逐次取极限](gamma_tensor_strip_limit_zh.md)得到带明确误差的伯努利数有理逼近。[奇素数端](gamma_tensor_strip_limit_prime_zh.md)给出正下密度的次数集合，其上既约分母乘误差趋于无穷。

[极限分数的密度一估计](gamma_tensor_strip_limit_density_zh.md)以相邻伯努利和的模素数差分及一个 \(p\) 进级数的零集分析，把上述奇素数分母障碍扩大到密度一的下标集合。

[素数幂两侧的下标](gamma_tensor_strip_limit_windows_zh.md)对 \(p^a\) 左侧 \(o(\sqrt a)\) 和右侧约 \(a\) 个下标给出分母障碍。辅助多项式用于控制 \(p\) 进对数，尚未得到欧拉常数的同类估计。

[奇数调和差分](gamma_odd_harmonic_lattice_zh.md)给出二进赋值和对数消去所需的质量整除条件。[最小支撑](gamma_odd_harmonic_support_zh.md)将质量一时的最小上限确定为不超过阶数的最大素数的平方。[调和输出](gamma_odd_harmonic_image_zh.md)在这个上限处确定全部可取值。仍需要对实余项的独立控制。

[缩短支撑后的联合取值](gamma_odd_harmonic_joint_zh.md)给出 \(N\ge m(2\sqrt m+2)\) 的显式范围。[素数幂修正](gamma_odd_harmonic_power_zh.md)给出固定 \(\delta>0\) 时 \(N\ge m^{1+\delta}\) 的渐近版本。[程序](verify_gamma_odd_joint.py)检验了 15 组参数的投影格。

[相邻倍数取整](gamma_odd_harmonic_height_zh.md)构造全部允许输出的一组低高度整数解。[先消去调和和](gamma_odd_harmonic_height_sharp_zh.md)将 \(m^{1+\delta}\le N\le m^2\) 时的总变差上界改进到 \((1+|S|+|A|)\exp(O_\delta(m\log m))\)。[插值核验](verify_gamma_odd_height.py)覆盖 54 组参数。

[实误差门槛](gamma_odd_harmonic_error_zh.md)给出绝对积分下界和稀疏伸缩的分母障碍。[逐项清除奇数分母](gamma_odd_local_zh.md)给出积分插值条件与整数满秩证明。[直接构造](gamma_odd_local_lift_zh.md)将任意允许的 \(S,A\) 实现为整系数解，在多项式支撑下高度仅为 \(m^{O(1)}(1+|S|+|A|)\)。[标准形检验](verify_gamma_odd_local.py)覆盖 14 阶，[直接公式](verify_gamma_odd_lift.py)覆盖 93 组。

[尾部最小代价](gamma_odd_local_norm_zh.md)给出任意有限阶矩下的对数修正成本和无理性的等价判据。[有限支撑](gamma_odd_local_finite_zh.md)把所需支撑和总变差控制在输入数值与精度倒数的多项式内。[分解核验](verify_gamma_odd_finite.py)覆盖 300 个乘积与 12 组对数和矩条件。

[有限阶阈值](gamma_odd_local_threshold_zh.md)把代价小于 \(1/2\) 精确转化成分母界。已有证书保证 \(m\le3321984\) 时成立。

[双指数逼近](gamma_ein_double_zh.md)构造 \(U=4F_3-3F_4-2w\)，原点全部导数为整数，正轴趋于 \(\gamma\)。[迭代导子的素数幂](gamma_ein_double_power_zh.md)给出整除下界及等号实例。[插值行公分母](gamma_ein_double_rows_zh.md)给出不限制 \(x,F_j\) 次数时的精确公式。[导数核验](verify_gamma_ein_double.py)覆盖 4769 项，[任意阶提取](verify_gamma_ein_double_hasse.py)覆盖 1248 项，[素数幂和行分母](verify_gamma_ein_double_rows.py)分别覆盖 98 和 1515 项。

[同时清分母](gamma_ein_double_simultaneous_zh.md)证明次数允许时所有归一化行可以同时任意指定。[有限核验](verify_gamma_ein_double_simultaneous.py)检查 42 个 101 阶矩阵。

[虚周期提取](gamma_ein_double_period_zh.md)与[重复零点](gamma_ein_double_repeat_zh.md)分离线性变量，在[增长阶数](gamma_ein_double_growing_zh.md)下可保留正比例的消失阶。[反射公式](gamma_ein_double_trace_zh.md)把两个坐标合为一个有整数递推的整函数，[精确核验](verify_gamma_ein_double_trace.py)覆盖 1205 项。[过渡点](gamma_ein_double_transition_zh.md)的 Mellin 积分与一阶矩分别为 \(\pi^2/9,-\gamma\pi^2/9\)，[数值检验](verify_gamma_ein_double_transition.py)核对了三项积分。

[过渡积分两端](gamma_ein_double_laplace_zh.md)给出归一化后丢失平移常数的反演公式。[拉盖尔截断](gamma_laguerre_cut_zh.md)及[短区间联合分母](gamma_laguerre_window_zh.md)之后，[四行独立性](gamma_laguerre_single_zh.md)给出 \(m=o(N)\) 时单个分母至少 \((N!)^{1/4-o(1)}\)。[实误差](gamma_laguerre_phase_zh.md)在 \(N=m^2\) 时只留密度零的可能例外。[多种截断的组合](gamma_laguerre_linear_zh.md)给出高度与分母的乘积下界和最短同余关系的精确指数。[有理数核验](verify_gamma_laguerre_cut.py)覆盖 1829 组，[矩阵核验](verify_gamma_laguerre_single.py)覆盖 45 组。

[共振项平移](gamma_laguerre_shift_zh.md)把精确有理关系的最小高度指数确定为 \(1/3\)，[递推核验](verify_gamma_laguerre_shift.py)检查了 22 组有限参数。[加权下界](gamma_laguerre_weighted_zh.md)给出在有理假设下高度 \((N!)^{h+o(1)}\) 的组合误差至少为 \((N!)^{-2h-o(1)}\)，其中 \(0\le h<1/2\)。

[短区间指数估计](gamma_laguerre_exponential_zh.md)在 \(\gamma\) 有理的假设下给出 \(|A_{0,N}-\gamma|\ge\exp(-(4+o(1))N)\)。[精确算术核验](verify_gamma_laguerre_exponential.py)覆盖 48 组参数。
[两个辅助多项式](gamma_laguerre_pair_zh.md)给出比指数 2 更小的误差所必需的共同整除条件。
[两坐标齐次下界](gamma_laguerre_two_zh.md)在 \(S=0\) 时把指数 \(3h\) 降到 \(h\)。
[两坐标核验](verify_gamma_laguerre_two.py)覆盖 66 组参数。[平方下标间距](gamma_laguerre_spacing_zh.md)给出 \(|\gamma-A_{m,m^2}|\le e^{-cm^2}\) 在 \(m\le X\) 中至多出现 \(O_c((\log X)^2)\) 次。

[双重节点的递推和舍入](gamma_bessel_report_zh.md)给出[三个独立方向](gamma_bessel_separate_zh.md)与[只含贝塞尔值的修正公式](gamma_bessel_odd_zh.md)。

















