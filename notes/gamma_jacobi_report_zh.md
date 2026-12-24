# 欧拉常数的整数线性式与调和分母

目前尚未证明欧拉常数 \(\gamma\) 无理。[两套独立的有限证书](gamma_10000_bound_zh.md)排除了分母不超过 \(10^{10000}\) 的所有有理数。以下是研究草稿，未经过独立审稿，也未判定首创性。与早期[指数周期研究](euler-mascheroni-exponential-period.md)的联系在于同时控制实数误差和各素数处的分母。本阶段的论证使用有理插值、有限差分和数论估计，未建立指数周期所需的张量算术几何比较定理。

对整数权重 \(c_s\)，记
\[
 S=\sum c_s,\quad A=\sum c_s H_{s-1},\quad L=\sum c_s\log s.
\]
[积分恒等式](gamma_jacobi_log_zh.md)把 \(S\gamma-A+L\) 化为一个实积分。若 \(L=0\)，所需的充分条件是存在无穷多组使
\[
 0<\operatorname{den}(A)|S\gamma-A|\longrightarrow0.
\]
若 \(\gamma=a/b\)，非零左端必大于等于 \(1/b\)。

## 哪些条件可以同时满足

取 \(N\) 为二次幂，\(1/2<\theta<1,\ h=\lfloor N^\theta\rfloor,\ B=h\log(N/h)\)。

* [节点链](gamma_jacobi_chain_zh.md)与[分组修正](gamma_jacobi_sparse_zh.md)给出 \(0<S\le e^{O(h)},\ A\in\mathbb Z,\ L=0\)，并消去 \(1/(s+j),0\le j<h\) 的矩。最大权重至多 \(e^{O_\theta(B)}\)。节点支撑由 \(O_\theta(N/B)\) 个长度 \(O(h)\) 的区间覆盖。未得到小实误差。
* [区间数下界](gamma_jacobi_gap_zh.md)表明，给定上述权重高度，若 \(S\ne0,\ \log\operatorname{den}(A)=o(N)\)，同尺度区间至少要有 \(\gg_\theta N/B\) 个。这个下界使用[几乎所有短区间内的素数下界](https://arxiv.org/pdf/2407.05651#page=2)。
* [无穷远展开](gamma_jacobi_laurent_zh.md)给出 \(S=1,L=0\) 且实误差严格为正，大小为 \(N^{-1}(h/N)^h e^{O(h)}\)。这个结论也适用较小的 \(h\)。当 \(h^2=o(N)\) 时，实际分母的对数至少为 \((1/8-o(1))N\)，乘分母后的误差发散。
* [光滑节点方法](gamma_jacobi_smooth_main_zh.md)保留 \(S>0,A\in\mathbb Z\) 和严格非零的小误差，但还含素数对数。[尺度限制](gamma_jacobi_smooth_scale_zh.md)解释了过短的整数关系为何可能同时使误差归零。

## 保持 S 和 L 不变时的修正

| 修正条件 | 最大权重的对数 | 说明 |
| --- | --- | --- |
| 宽区间，不交二元组，各节点满足二项式整除 | \(\tfrac32B+O_\theta(h)\) | [上下界相合](gamma_jacobi_pair_sharp_zh.md)，调和投影为非零整数 |
| 两倍节点，短区间内消去 \(h\) 个有理函数 | 至少 \(2B-O(h)\)，可到 \(3B+O(h)\) | [解析下界](gamma_jacobi_pair_bound_zh.md)与[半整数极点构造](gamma_jacobi_half_residue_zh.md)，指定大素数分母 |
| 两倍节点，短区间内按指定方式消去 \(2h+1\) 个多项式矩 | \(4B+O(h)\) | [Beta 积分](gamma_jacobi_beta_cost_zh.md)，指定大素数分母 |

[连续约分](gamma_jacobi_carry_zh.md)把问题缩到末项取整的距离。距离可能与最后的网格间距相当。以上修正本身均有 \(S=0\)。

## 有限复核

[节点链](check_gamma_jacobi_chain.py)检查了 75 个首坐标列。[分组修正](check_gamma_jacobi_sparse.py)检查了 4012 个大素数的主元和已处理素数的保持性。[Beta 积分](check_gamma_jacobi_beta_cost.py)核对 161 例，[半整数插值](check_gamma_jacobi_half_residue.py)核对 55 例，[宽区间](check_gamma_jacobi_pair_sharp.py)核对 36 例。各项检验针对相应公式，未覆盖全部渐近结论或全部组合。

较早路线的结果另见[伸缩判据](gamma_dilation_report_zh.md)和[七素数与八素数](gamma_cubic_report_zh.md)。

