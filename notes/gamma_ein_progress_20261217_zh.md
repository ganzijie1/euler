# 从 Schanuel 的平移方法到欧拉常数的无理性

2026 年 12 月 17 日研究记录。无理性尚未证明。下文将可用有理算术逐步核验的结果、尚需独立复核的研究推导和缺失的论证分开列出。没有认定任何结果首创。

## 哪一步还缺失

设 \(q\) 是任意有理数。取正实轴上的两个函数
\[
 F(x)=\operatorname{Ein}(x)=\int_0^x\frac{1-e^{-t}}t\,dt,\qquad
 V(x)=E_1(x)=\int_x^\infty\frac{e^{-t}}t\,dt.
\]
它们满足 \(F(x)-V(x)=\log x+\gamma\)。若 \(\gamma=q\)，则 \(F(1)-V(1)-q=0\)。如果有一个保持这个数值关系的变换，只平移 \(F(1)\) 而固定 \(V(1),q\)，就会得到矛盾。

[OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)与[周期比较预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)启发了对这类平移的研究。[多参数取值](gamma_ein_value_orbit_zh.md)说明，借助 \(E\) 函数的代数零点除法定理，微分 Galois 群的平移能用于只含 \(E\) 函数值的关系。\(V\) 来自无穷远的积分，其加入后还缺相应的零值保持定理。[两端条件](gamma_ein_boundary_orbit_zh.md)给出了平移在原点和无穷远分别受到的约束。

材料中用到了张量范畴和算术估计。[拉普拉斯积分的张量计算](gamma_laplace_tensor_zh.md)说明，仅用所列张量关系仍允许把 \(\Gamma(1+z)\) 乘以 \(e^{cz}\)，这会改变一阶导数。该计算没有排除其他算术几何方法。

## 一项可独立检查的替代目标

对 \(q\in\mathbb Q\)，令 \(H_n=\sum_{j=1}^n1/j,\ H_0=0\)。有
\[
 e(\gamma-q)=\sum_{n\ge0}\frac{H_n-q}{n!}
             -\int_0^\infty\frac{e^{-t}}{1+t}\,dt .
\]
两边的等式由 \(e^xF(x)\) 的 Taylor 系数和换元直接给出。[Fischler 与 Rivoal 论文的猜想 3 和命题 2](https://arxiv.org/pdf/2301.13518#page=6)若在此特例中成立，即可排除右端为零。已有[双向系数分析](euler-mascheroni-exponential-period.md:31376)确定了形式除法中唯一未定的常数。两个方向的解析条件分别将它定为上式右侧的级数值与积分值。仍须证明两者相等会迫使共同值为代数数。该级数值本身超越。

## 从哪一类有理逼近还能期待证明

要用有理分数 \(p_j/q_j\) 证明无理性，足以构造无穷多个非零的 \(|q_j\gamma-p_j|\) 趋于零。因为若 \(\gamma=a/b\)，每个非零值都至少为 \(1/b\)。

[加权构造](gamma_ein_filter_zh.md)把 \(b\operatorname{Ein}(w^{b-1})-(b-1)\operatorname{Ein}(w^b)\) 乘以指数函数和一个整系数多项式，再取 Taylor 系数的比。参数 \(n=2^b+(1-1/b)2^{b-1}\)。[有理区间检查](certify_gamma_ein_filter.py)用 Euler–Maclaurin 公式和有理尾项界，得到以下有限结果。

| \(b\) | 偏小与偏大个数 | 最简分母最少位数 | \(\lfloor\log_{10}\min_j\lvert q_j\gamma-p_j\rvert\rfloor\) |
|---|---|---|---|
| 9 | 5 与 4 | 1035 | 911 |
| 10 | 5 与 5 | 2074 | 1848 |

[窗口内的误差](gamma_ein_filter_sample_zh.md)负对数通常为 \((1/2+o(1))n\log b/b\)。[最简分母估计](gamma_ein_filter_typical_zh.md)进一步推得，对于每个固定 \(\epsilon>0\)，在长度 \(b\lfloor n/b^4\rfloor\) 的窗口中，除去比例趋零的偏移后，
\[
 \log |q_j\gamma-p_j|\ge (1-1/\sqrt 2-\epsilon)n .
\]
该推导尤其依赖[特征根的分离](gamma_ein_filter_inverse_zh.md)，需要独立复核。有限样例没有检验渐近量词。即使上述估计成立，它仍给稀疏的特殊下标留下可能性。

## 计算修正与复核范围

驻点比较必须保留 \(e^{-2\pi i n}\)，因为 \(n\) 可为非整数。较早的步长二差分还修正过首项因子和递推下标，见[总索引](gamma_ein_report_zh.md)。[特征矩阵检查](verify_gamma_ein_filter_inverse.py)中，两个分式在 \(z=1\) 附近相减会损失有效数字，已改为几何和的对数导数。8 组矩阵均通过数值检查，矩阵残差最大约 \(3.3\times10^{-12}\)。这些计算只复核公式与取样点。

另一路的[两层插值](gamma_ein_gauss_cost_zh.md)与[整导数组合](gamma_ein_integral_interp_zh.md)控制了原点的整数倍。辅助多项式在正实轴上的误差仍然无法同时压低。目前这些结果对 \(\gamma\) 有理与否都相容。

## 单个绕数和多个绕数能分别说明什么

令 \(X=e,\ Y=e\operatorname{Ein}(1),\ G=eE_1(1)\)。从 [Fischler 与 Rivoal 的命题 3.1](https://arxiv.org/pdf/2610.16603#page=6) 出发，先分解 \(E\) 函数的指数部分，再绕原点 \(k\) 圈，就得到[绕数变换](gamma_ein_winding_zh.md)
\[
 \Phi_k(X)=e^z,\qquad
 \Phi_k(Y)=G-2\pi i k e+(\gamma+2\pi i k)e^z .
\]
其中 \(z=1\) 恢复原数。若 \(\gamma=q\in\mathbb Q\)，则
\[
 \Phi_k(Y-qX)=G+2\pi i k(e^z-e).
\]
这说明零绕数下出现常值与其他绕数下出现非常值完全相容。固定直线的办法在这里缺少能把一个绕数下的条件传给另一个绕数的算术论证。

[多项式判据](gamma_ein_fixedfield_zh.md)把问题写成
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 \{v\in\mathbb Q[X,Y]:\Phi_0(v)\text{ 为常数}\}=\mathbb Q .
\]
最短的证明是对 \(P(e^z,G+\gamma e^z)\) 在 \(z=1\) 处求导。若 \(P\) 非常数而上式恒定，则
\(\gamma=-P_X(X,Y)/P_Y(X,Y)\)。两个偏导不可能同时为零，因 \(X,Y\) 代数独立。另一方面，最高齐次项满足 \(P_d(1,\gamma)=0\)，故 \(\gamma\) 代数。它同时属于纯超越域 \(\mathbb Q(X,Y)\)，只能为有理数。反向取 \(P=Y-qX\) 即可。初稿将判据延伸到整个分式域时遗漏了一类可能，即 \(G=\alpha\gamma+\beta\)，其中 \(\alpha,\beta\in\mathbb Q\)。修正后的证明区分了两个环。

对于不同的正代数端点，[两绕数](gamma_ein_double_winding_zh.md)和[多阶对数矩](gamma_ein_moment_winding_zh.md)给出共同常值的限制。最高阶为 \(d\) 时，取 \(d+1\) 个不同绕数已足以使共同常值只来自所取的代数系数域。这个结果不含从一个绕数推到另一个绕数的步骤。

[素数端点的推导](gamma_ein_prime_winding_zh.md)使用 Schanuel 命题，允许删去至多一个素数。[同一素数的多级端点](gamma_ein_power_invariant_zh.md)讨论有理假设下可能出现的额外关系。[符号计算](verify_gamma_ein_winding.py)检查了至第八阶的部分系数，包含 \(p=2\) 时不可遗漏的二次项。

## 后续进展与尚缺的证明

在端点 1 加入二阶对数矩后，[两条直线上的三阶求导](gamma_ein_two_moments_zh.md)把共同常值所需的绕数降至两个相异且不相反的整数。零绕数与非零绕数之间仍缺少传递步骤。

另一条路线来自 [Hessami Pilehrood 两位作者关于欧拉常数的论文](https://arxiv.org/pdf/1010.1420#page=8)。记
\[
 q_n=\sum_{j=0}^n\binom nj^2j!,\qquad p_n=\sum_{j=0}^n\binom nj^2j!(2H_{n-j}-H_j).
\]
该文给出 \(p_n/q_n-\gamma\sim2\pi e^{-4\sqrt n}\)。这里的[全部下标分母估计](gamma_ein_hp_uniform_zh.md)推得，对任意 \(c<1/4\) 及充分大 \(n\)，约分后的正分母 \(b_n\ge \exp(c n\log n)\)。因此原逼近即使约分，也无法给出趋零的整数线性形式。推导包括五维微分系统、在不规则奇点剥离指数因子的秩估计，以及用 \(i!\) 加权的高阶消失行。相关有限核验见[检查脚本](verify_gamma_ein_hp_uniform.py)。

令
\[
 U_n=p_n-\gamma q_n,\quad V_n=n^2U_{n-1}+1,\qquad
 \rho_n=\min_{xU_n+yV_n+z=0}\max(|x|,|y|,|z|),
\]
其中最小值取遍非零整数三元组。[两个积分的关系](gamma_ein_hp_gap_zh.md)给出
\[
 \limsup_{n\to\infty}\frac{\log\rho_n}{n\log n}
 =\begin{cases}1/2&\gamma\in\mathbb Q,\\2&\gamma\notin\mathbb Q.\end{cases}
\]
相邻关系的叉积迫使上极限至少为 \(1/2\)。有理假设下，抽屉原理给出相同上界。要证明无理性仍需严格超过 \(1/2\)。若某种办法只用了 \(U_n,V_n\) 的有理候选递推而没有用到真正的积分边界，它无法直接区分候选值。

[带权 Mellin 积分](gamma_ein_hp_mellin_zh.md)单独跟踪了实际边界。允许 \(2n+2\) 次后，[整数坐标构造](gamma_ein_hp_lift_zh.md)能用归一化指数级数中大小 \(O(n^3)\) 的整数系数表示任一固定候选方向。[阶乘尾项估计](gamma_ein_factorial_tail_zh.md)说明，若 \(\gamma\) 有理，则 \(G=eE_1(1)\) 必有 \(\operatorname{dist}(n!G,\mathbb Z)\ge e^{-Cn}\) 对充分大 \(n\) 成立。尚未构造出违反此界的子列。在这一带权积分族中，直接强制负整数留数消失的数量受到 \(O(n/\log n)\) 的限制，推导这一限制时 \(\gamma\) 在两个积分之间完全抵消。

以上均为研究推导和有限复核，暂未完成独立同行审核，也不主张首创。
