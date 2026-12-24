# 从张量子商到整函数伸缩

目前没有证明 \(\gamma\) 无理。下面的推导是研究草稿，尚未经独立审稿，也未核定首创性。

## 正则奇点方法的适用范围

[OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)将复数写成路径积分，在代数端点情形使用算术轨道与固定直线判据。[配套论文](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)的几何比较构造利用正则奇点性质。

[微分 Galois 群计算](gamma_affine_regular_zh.md)表明，从有限多个 \(E_1(P_i(x))\) 和指数函数的联络出发，直接取张量、对偶和子商得到的正则奇点表示会消去积分常数的平移。这里 \(P_i\) 是零点取零的非恒定多项式。这个限制针对指定联络，不涉及所有可能的几何实现。

## 另一种实现

[三阶整函数构造](gamma_mellin_entire_zh.md)将问题归结为全素数伸缩方程。取 \(b\ne0\)，有
\[
 (1+t\partial_t)\big(6b(e^{-t^2}-e^{-t^3})+2at^2e^{-t^2}\big)
 =\sum_p (U_p(t)-U_p(pt)).
\]
所有分量均可取为整函数，零点的所有导数为整数，在每个圆盘上伸缩前后绝对正规收敛，零频率给出
\[
 \lim_{t\to+\infty}U_2(t)=(b\gamma-a)/\log2 .
\]
其余分量的一范数之和有限。证明无理性需要对每个有理候选排除 2 分量也可积的情形。整导数与三阶增长的构造没有使用这个极限非零的假设。

[直接截断](gamma_mellin_tail_zh.md)在 \(h\) 处给出带 \(e^{-h^2}\) 级误差的有理数。可惜[实际分母](gamma_mellin_factorial_zh.md)的对数渐近于 \(12h^3\log h\)。两项[共用截断阶](gamma_mellin_common_zh.md)也有同阶的分母下界。

## 可复核的中间结果

- [有限阶最优分母](gamma_mellin_exact_zh.md)通过 \(1/l\) 的前向差分给出逐素数公式。[整数检查](check_gamma_mellin_cost.py)覆盖 209 个截断及 36 个平方截断。
- [核的实轴一致估计](gamma_mellin_bessel_zh.md)、[频率分块](gamma_mellin_uniform_zh.md)、[归一化圆盘](gamma_mellin_disk_zh.md)和[整导数与最优参数数目](gamma_mellin_integer_disk_zh.md)展示了可同时满足的解析与算术条件。
- 另一组含 \(e^{-t}\) 的核具有[临界半径](gamma_mellin_radius_zh.md) \(1/e\)。[最大公因数检验](check_gamma_mellin_radius.py)在 \(49\le n\le5000\) 内没有例外，证明只要求充分大时成立。
- [局部满秩](gamma_lift_integral_zh.md)和[有理极限对照](gamma_lift_control_zh.md)有[84 组矩阵检查](check_gamma_lift_integral.py)及[292 组矩检查](check_gamma_lift_control.py)。[截断检验](check_gamma_mellin_tail.py)对原函数及有理极限对照各取了 5 个整数点。有限检查不能替代渐近证明。
## 从端点截断到整数递推

[两次积分](gamma_mellin_iterated_zh.md)后，假设 \(\gamma=a/b\) 会给出一个含 \(\pi^2\) 的超越极限。对一次原函数用对数坐标，[逐素数估计](gamma_mellin_logradius_zh.md)和[线性项](gamma_mellin_linear_zh.md)给出 Taylor 系数公共分母的渐近式。对固定 \(a,b\)，前两项相同。[系数检查](check_gamma_mellin_logradius.py)覆盖 571 个参数，[抵消检查](check_gamma_mellin_linear.py)覆盖 406 例，含 24 次抵消。

[割线积分](gamma_mellin_saddle_zh.md)给出趋于 \(\gamma\) 的有理部分和 \(S_n\) 及其误差，见[数值核对](check_gamma_mellin_saddle.py)。从[同号窗口](gamma_mellin_window_zh.md)出发，经过[高阶差分](gamma_mellin_window_diff_zh.md)、[不同步长的乘积](gamma_mellin_window_product_zh.md)与[整递推](gamma_mellin_window_recur_zh.md)，得到[完全有理的极限判据](gamma_mellin_window_limit_zh.md)。若 \(\gamma\) 是有理数，判据中的最小值趋于真实分母。要证明无理性，还须从独立的算术估计推出它无界。[两组对照与目标序列的计算](check_gamma_mellin_window.py)只搜索到乘数 60，未进入目标序列的渐近同号区。
## 分母范围与仍缺的估计

[百万位证书](gamma_million_bound_zh.md)把此前排除的分母范围扩到 \(10^{1000000}\)，独立核对了贝塞尔区间和 Arb 区间。结合窗口极限判据，若归一化最小值趋于有限值，它必须是大于 \(10^{1000000}\) 的整数。这个断言不包含有效的窗口起点。

另一个[素数前一阶同余](gamma_mellin_prime_end_zh.md)给出了同样极限而分子被素数整除的近似。[伸缩参数与最后余数](gamma_mellin_laurent_zh.md)给出等价的最近整数条件。对这一条件的逆向推导使用了无理性，不能当作证明。
