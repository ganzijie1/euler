# 线性伸缩区间的最小公共分母主项

沿用[正整数伸缩条件](gamma_ein_scale_grh_zh.md)，记最小公共分母为 \(D(d,M)\)。结合[单位群同态](gamma_ein_scale_units_zh.md)和下述差分估计，可得对充分大的绝对常数 \(C\)，
\[
 Cd\le M\le d^2\quad\Longrightarrow\quad
 \log D(d,M)=d\log(d/\sqrt M)+O(d).
\]
这里不使用 GRH。本篇为研究推导，尚待独立复核。

## 局部参数

由[分数插值](gamma_ein_scale_fractions_zh.md)只需考虑 \(m=\lfloor M/d\rfloor<q\le d\) 的素数。取 \(K=10000\)，再取 \(C\) 充分大，设
\[
 P=q^e\le M/K<qP,\quad N=\min(\lfloor M/P\rfloor,q-1),\quad
 \phi=P-P/q,\quad s=\max(0,\lfloor(d-P/q)/\phi\rfloor).
\]
这里 \(e\ge1,\ N\ge K,\ d/P\le 2NK/C\)。将证明分母的 \(q\) 赋值至多为 \(s+2\)。

按[格对偶](gamma_ein_scale_lattice_zh.md)，取模 \(q^h\) 的整值多项式 \(f\)，次数小于 \(d\)，在 \(xy\le M\) 上满足加性 \(f(xy)=f(x)+f(y)\)。除去全部二项式系数的公共 \(q\) 因子，同时降低模数，故可假定至少一项系数为单位。反设 \(h\ge s+3\)，缩小到 \(h=s+3\)。单位群同态记为 \(\chi\)，\(u=f(q)\)。在 \(1\le n\le M\) 上
\[
 f(n)=v_q(n)u+\chi(n/q^{v_q(n)}).
\]
因此 \(u,\chi\) 中至少有一个取单位值，否则前 \(d\) 点及全部二项式系数均被 \(q\) 整除。

## 顶层的短区间

令 \(\Delta\) 为前向差分，\(\Delta_P=(1+\Delta)^P-1\)。因 \(\Delta_P=\Delta^P+qB(\Delta)\)，其中 \(B\) 是整系数多项式，取
\[
 k=\lfloor d/P\rfloor+h+1 .
\]
展开 \(\Delta_P^k f\)，凡未带 \(q^h\) 的项都含次数至少为 \(d\) 的差分。因此 \(f(Pt)-eu\) 模 \(q^h\) 是 \(t\) 的次数小于 \(k\) 的整值多项式序列。它在 \(1\le t\le N\) 上等于 \(\chi(t)\)，满足有限乘法关系。因 \(N\ge32k,\ q>k\)，[大素数引理](gamma_ein_scale_fractions_zh.md)给出
\[
 \chi(t)=0\quad(1\le t\le N),\qquad f(0)=eu .
\]

## 从有限区间延拓到全部整数

写 \(g_e(n)=\sum_{i=1}^e {\bf1}_{q^i\mid n}\)，并设
\[
 W(n)=
 \begin{cases}
 \chi(n/q^{v_q(n)})& P\nmid n,\\
 0 & P\mid n .
 \end{cases}
\]
则 \(f=ug_e+W\) 在 \(1,\ldots,NP\) 成立。若 \(\chi\) 的像的阶为 \(q^b\)，则 \(0\le b\le h<q-1\)。对每个模 \(P\) 的类 \(r\)，\(W(r+Pt)\) 关于 \(t\) 模 \(q^h\) 是次数至多 \(b\) 的多项式。事实上单位群的主单位部分由 \(1+q\) 拓扑生成，主单位上的同态通过 \(\log_q(1+z)/\log_q(1+q)\) 给出，这里的 \(\log_q\) 表示 \(q\) 进对数。因 \(v_q(z)\ge1\)，对数级数除以 \(\log_q(1+q)\) 后第 \(i\) 项系数赋值至少 \(i-1-v_q(i)\)，\(i>b\) 时至少为 \(b\)。所以 \(\Delta_P^{b+1}W=0\)。

再用 \(\Delta^P=\Delta_P-qB(\Delta)\)，得 \(\Delta^{(2b+1)P}W=0\)，因为含至少 \(b\) 个 \(q\) 因子的项消去整个像。对 \(g_e\) 类似，\(\Delta^{hP}g_e=0\)。因 \(NP\ge\max(d,(2h+1)P)\)，差分递推把等式延伸到全部整数。

## 乘单位的差

取使 \(\chi(a)\) 阶为 \(q^b\) 的正整数单位 \(a\)。由全域等式，
\[
 f(an)-f(n)=\chi(a)(1-{\bf1}_{P\mid n}).
\]
故右边的 \(d\) 阶差分恒零。[周期单位向量的精确差分赋值](gamma_ein_scale_general_zh.md)给出 \(b\le s\)。于是 \(u\) 必为单位。

## 阶数矛盾

上述对数展开还有更精确的推论。对 \(1\le i\le b\)，\(\Delta_P^i W\) 的值全部在 \(q^{i-1}\operatorname{im}\chi\) 中。因为次数小于 \(i\) 的部分在差分后为零，其余部分系数至少带 \(i-1\) 个 \(q\) 因子。故展开
\[
 \Delta^{(b+1)P}W=(\Delta_P-qB(\Delta))^{b+1}W
\]
后每一项都为零。此结论在 \(b=0\) 时也成立。

取 \(j=P-1+(s+2)\phi\)。因 \(s+3<q-1\)，有 \(j\ge(s+1)P\) 及 \(j\ge d\)。故 \(\Delta^j f=\Delta^j W=0\)。但 \(g_e\) 在一个周期内的 \(j\) 阶差分最小赋值恰为
\[
 \left\lfloor(j-P/q)/\phi\right\rfloor=s+2<h.
\]
这与 \(u\) 为单位及 \(f=ug_e+W\) 矛盾。故原始的多项式不能达到模 \(q^{s+3}\)。未作原始化时，结论为 \(q^{s+2}f(0)=0\)，即所需局部上界。

## 合并

下界使用 \(\sqrt M<q\le d\) 上的[单周期差分条件](gamma_ein_scale_powers_zh.md)，给出
\[
 \log D\ge\sum_{\sqrt M<q\le d}
 \left\lfloor\frac{d-1}{q-1}\right\rfloor\log q
 =d\log(d/\sqrt M)+O(d).
\]
上界中所有额外的 \(2\log q\) 合计 \(O(d)\)。\(e=1\) 的范围是 \(q>\sqrt{M/K}\)，将求和下限减小至这里仅增加 \(O_K(d)\)。\(e\ge2\) 时 \(s\le 2d/q^2\)，总和也是 \(O(d)\)。由此得到主项。固定 \(M/d\ge C\) 时即为 \(\tfrac12d\log d+O_{M/d}(d)\)。

这一结论描述矩条件与对数条件的算术成本。它没有给出对 \(\gamma\) 的小线性形式，也未证明其无理性。

## 有限复核与小区间的例外

[整数矩阵计算](verify_gamma_ein_scale_linear.py)使用两次 Hermite 标准形求最小分母。先取
\(E_{x,y}=\delta_{xy}-\delta_x-\delta_y+\delta_1\)，\(xy\le M\)。这些向量生成质量与对数矩全零的整数格，因为逐次分解合数后仅余素数及一，素数项由对数条件消去。以 \(1\le j<d\) 的二项式矩为坐标，若这些向量生成的格为 \(\Lambda\)，则最小分母是 \(\delta_1\) 的矩向量在商群中的阶。这可由加入此行前后的格指数之比求得。\(M\ge2d\) 时取 \(E_{2,i}\) 可知满秩。

对 \(3\le d\le30\)，\(M=kd,kd+1\)，\(k=2,3,4,8,16,32\)，共 336 组。按实际 \(M\) 计算周期差分必要因子 \(p^{\max(0,s_p-v_p(e_p))}\)。334 组最小分母恰为这些因子的乘积。另两组 \((d,M)=(4,8),(12,24)\) 的必要乘积分别为 3 和 5775，实际为 21 和 132825。

多出的因子分别为 \(q=7,23\)。两例均有 \(q=2d-1\)，模 \(q\) 的最小正二次非剩余分别为 3 和 5，平方均大于 \(M\)。取 \(f(x)=x^{d-1}-1\bmod q\)。对 \(xy\le M\)，不可能两因子都是非剩余。若一个因子为 \(q\)，则另一个为一。故 \(f(x)f(y)=0\)，从而 \(f(xy)=f(x)+f(y)\)。由于 \(f(0)=-1\)，格对偶强迫额外因子 \(q\)。这些小参数检验只说明有限情形，主项的证明要求 \(M/d\) 达到充分大的绝对常数。
