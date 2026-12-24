# 候选格的精确余体积与次主项

取[本原列](gamma_cmf_primitive_zh.md)的 \(N_1=\cdots=N_{r-1}=n,\ N_r=m\in\{n,2n\}\)。令
\[
 h=(r-1)H_n+H_m,\qquad
 \Lambda_c=\{x\in\mathbb Z^r:x(V-cU)=0\},\quad
 B_c=\operatorname{den}(h-c).
\]
这里取 \(z=1\) 且 \(c\) 为有理数。由 \(V=v+hU\) 和两列本原性，\(B_c(V-cU)\) 是本原整数列，故
\[
 \operatorname{covol}\Lambda_c=B_c\|V-cU\|_2 .
\]
事实上将核的整数基补入一个与法向量配对为 1 的整数行，所得平行体体积为 1，高为本原法向量长度的倒数。

## 取 \(r=3,\ m=2n\)

此时反向下标 \(i=n-j\)，主尺度 \(R=\sqrt n\)。记
\[
 A_n(c)=\frac{\operatorname{covol}\Lambda_c}{B_c\|U\|_2}.
\]
由[两重鞍点估计](gamma_cmf_112_error_zh.md)，对 \(h'=0,1,2\)，各坐标 \(V_{h'}/U_{h'}-\gamma\sim2\pi e^{-4R}\)。确实幂 \(j^{h'}=(n-i)^{h'}\) 在两个鞍点处同除以 \(n^{h'}\) 均趋于 1。该式也可直接由导数加权和的围道推导得到。因此对每个固定有理数 \(c\)
\[
 A_n(c)\sim
 \begin{cases}
 |\gamma-c|,& c\ne\gamma,\\
 2\pi e^{-4\sqrt n},& c=\gamma .
 \end{cases}
\]
这给出不使用近似公因子界的两个不同量级。对所有 \(c\) 同时有
\[
 \left|A_n(c)-|\gamma-c|\right|\le(2\pi+o(1))e^{-4\sqrt n}.
\]

固定两个有理数 \(c_1,c_2\) 时，\(B_{c_1}/B_{c_2}\) 在 \(\operatorname{den}(c_1-c_2)\) 的倒数与该分母之间。于是无需计算调和数分母也有
\[
 \lim_{n\to\infty}\frac1{\sqrt n}\log
 \frac{\operatorname{covol}\Lambda_c}{\operatorname{covol}\Lambda_0}
 =
 \begin{cases}0,&c\ne\gamma,\\-4,&c=\gamma.\end{cases}
\]
由此，若能对每个固定有理数 \(c\in(0,1)\) 找到无穷多个 \(n\) 使余体积之比至少为 \(e^{-3\sqrt n}\)，即足以排除有理性。前文最短关系的主项仍不足以给出该尺度上的下界。
