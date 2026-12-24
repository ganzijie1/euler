# 欧拉常数无理性的研究进度

**尚未证明欧拉常数无理。** 这里区分可用整数复核的结论、理论推导和未证明的关键条件。推导为研究草稿，未经过独立审稿，也未核定首创性。

## 可独立复算的有限结果

若 \(\gamma=p/q\) 为既约分数，则 \(q>10^{10000}\)。[证明与误差界](gamma_10000_bound_zh.md)附有两种完整实现。两者各自给出了包住 \(\gamma\) 的整数区间与行列式为 1 的一对分数。只用有限精度计算，尚不能排除分母更大的全部有理数。

## Schanuel 路线的关键困难

[OpenAI 的周期预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)在辅助比较中用到了正则奇点性质。这里的拉普拉斯核在无穷远处有不规则奇点。把输入侧换成正则奇点的幂零系统后，拉普拉斯变换的比较矩阵是 \(\Gamma(1+J)\)，当 \(J^2=0\) 时是 \(I-\gamma J\)。

[张量积公式](gamma_laplace_tensor_zh.md)精确地遗漏了一个参数。将全部比较矩阵改成 \(e^{cJ}\Gamma(1+J)\) 不改变任一阶的 Beta 张量恒等式，却可把一次系数改成任意有理数。实积分的归一化能确定真实系数。仍缺把这种归一化与各素数处的整性相联系的证明。

[普通幂格与除幂格](gamma_laplace_lattice_zh.md)给出一种具体的检验。若 \(\gamma=a/b\)，则消去一次项所需的比较商在缩放后为 \(e^{at}\)。在 \(\mathbb Q[t]/(t^{m+1})\) 内，包含普通整数幂格并对这个商稳定的[最小格指数](gamma_laplace_single_zh.md)为
\[
 \prod_{n=1}^{m}\prod_{p\nmid a}p^{\lfloor n/p\rfloor}.
\]
其对数为 \(\tfrac12 m^2\log m+O_a(m^2)\)。通常的对称张量整格可以承担这个代价。若能从该假设独立推出一个指数主项更小的稳定扩格，就能得到矛盾。[整数矩阵检验](check_gamma_laplace_single.py)核对了 80 个指数。

## 换坐标的取舍

[允许任意有理形式坐标](gamma_laplace_coordinate_zh.md)时，指数复合的两侧可以各承担一半阶乘分母。[形式群具有整性且其微分有理](gamma_laplace_rational_form_zh.md)时，至少一侧承担全部主项。若去掉形式群整性，[固定有理微分](gamma_laplace_optimum_zh.md)的最优比例严格超过一半，所有这些微分的下确界恰为一半。[局部速率](gamma_laplace_rates_zh.md)附有 [230 项有限检验](check_gamma_laplace_rates.py)。上述结论涉及指定的形式坐标和分母定义。

## 实数误差与分母

[奇数 ζ 值的正矩](gamma_odd_moments_zh.md)把 \(2\gamma-1\) 写成快速收敛的无穷级数。减去前 \(M\) 个 Dirichlet 项后，按绝对值控制的[最佳误差](gamma_odd_tail_zh.md)量级为 \(M^{-1/2}e^{-4\pi M}\)。[固定底数的两尺度组合](gamma_odd_denominator_zh.md)可消去对数并保证实误差非零，其实际分母增长过快。[光滑节点](gamma_odd_smooth_zh.md)提供大量整数关系，[四点约束](gamma_odd_four_zh.md)说明共同清分母仍然有代价。

另一组[Jacobi 积分方法](gamma_jacobi_report_zh.md)可同时完成对数消除、调和整数性与若干有理矩条件。最终仍需构造 \(S,A\in\mathbb Z\) 使 \(0<|S\gamma-A|\to0\)。这两条路线都没有完成该条件。

