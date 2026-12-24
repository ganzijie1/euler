# 局部单位类极限的下一阶

取 \(p\ge5\)，\(q=p^h,\ m=q/p\)。沿用[平均递推](gamma_toeplitz_trace_zh.md)，写 \(t_h=T_{h,p}-pT_{h-1,p}\)。对正整数 \(b\) 且 \(p\nmid b\)，沿 \(q\bmod 2b\) 固定的子序列，有
\[
 \lim_h\frac{t_h(b)-bt_h(1)-(p-1)b\log_p b}{q}
 =4\sum_{j=1}^{b-1}\left[\log_p\Gamma_p(1-r_j)+
 (s_j-r_j)\log_p(2b)\right]
\]
其中 \(\Gamma_p\) 是 Morita 函数，\(r_j=\{jq/(2b)\},\ s_j=\{jm/(2b)\}\) 在该子序列上固定。

## 证明

\(t_h\) 的和式只留下单位下标 \(1\le a\le(q-1)/2\)，以下求和带星号均排除 \(p\) 的倍数。记 \(d_a=\lfloor2ba/q\rfloor\)。对 \(y=2ba\)，Bernoulli 展开给出
\[
 4qG_p(y/q-d_a)=4y(\log_p y-1)-4q(d_a+1/2)\log_p y+O_p(q^2).
\]
单位下标上的误差经求和仍为 \(O_p(q^2)\)。比较 \(b\) 和 1 的和式后，不含 \(q\) 因子的项为
\[
 8b\log_p b\sum_a^*a=b\log_p b(q^2-pm^2+p-1).
\]
余下除以 \(q\) 后，除趋于零项外为
\[
 2(b-1)\sum_a^*\log_p(2a)-2\sum_a^*\log_p b
 -4\sum_a^*d_a\log_p(2ba).
\]
前两项趋于零，因单位数目为 \((q-m)/2\)，且单位乘积的对数趋于 \(\log_p\Gamma_p(1/2)=0\)。

最后将 \(d_a\) 写成阈值 \(jq/(2b)\) 的穿越次数。对每个 \(1\le j<b\)，不超过该阈值的单位数目趋于 \(s_j-r_j\)，其乘积的对数趋于 \(\log_p\Gamma_p(1-r_j)\)。减去这些前缀和即得结论。

## 分裂素数处的非消失

当 \(b>1,\ p\equiv1\bmod 2b\) 时，极限变成
\[
 C_p(b)=-4\sum_{j=1}^{b-1}\log_p\Gamma_p(j/(2b)).
\]
这里用到 Morita 反射公式。由 [Gross–Koblitz 公式](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/gross_koblitz.pdf)，对应的高斯和 \(G_j\) 满足
\[
 \log_p G_j=\log_p\Gamma_p(j/(2b)),\quad
 v_p(G_j)=j/(2b),\quad |G_j|_\infty=\sqrt p .
\]
故 \(C_p(b)\ne0\)。否则代数数 \(\alpha=\prod_{j=1}^{b-1}G_j\) 在所选嵌入下的对数为零。取四次幂后 \(\alpha^4/p^{b-1}\) 是局部单位且对数为零，必为单位根。然而其复绝对值为 \(p^{b-1}\)，矛盾。

更一般地，固定 \(p\) 并取所有奇数 \(b>1\) 满足 \(2b\mid p-1\)。这些 \(C_p(b)\) 在 \(\mathbb Q\) 上线性无关。若整数系数乘积 \(\prod_b\alpha_b^{n_b}\) 的对数为零，则它的某个幂为 \(p\) 的整数幂乘单位根，故在所有共轭嵌入上的 \(p\) 进赋值相同。对单位 \(v\) 作用后，各项赋值为
\[
 \sum_{j=1}^{b-1}\{vj/(2b)\}
 =\frac{b-1}2+\frac{2W_b(v/2)-W_b(v)}{4b}.
\]
该等式由[倒数尺度中的权重](gamma_toeplitz_reciprocal_zh.md)给出。按[全部奇特征](gamma_toeplitz_weight_zh.md)的分解，右端每个本原奇特征系数均非零，因新增乘数 \(2\chi(2)-1\) 不为零。取有非零系数的最大 \(b\) 的本原奇特征，即得矛盾。

## 实端的同一批分母

若 \(p\equiv1\bmod 2b\)，则 \(q\equiv1\bmod 2b\)。在[有理尺度公式](gamma_toeplitz_rational_zh.md)中
\(K(y)=y+\cdots+y^b\)，因模 \(1+y^b\) 时它等于 \(2y/(1-y)\)。由此
\[
 \frac{T_h(b)-bT_h(1)}q=
 C_\infty(b)+\frac bq(\beta_{q/b}-\beta_q),
\]
其中
\[
 C_\infty(b)=b\log b+(b-1)\log\pi
 -2\sum_{j=1}^{b-1}g(j/(2b)).
\]
最后的余项为 \(O_b(q^{-3})\)，且 \(b>1\) 时为负数。用[倒数尺度公式](gamma_toeplitz_reciprocal_zh.md)也可将此常数写为
\[
 C_\infty(b)=b\big(\log(\pi/2)-\beta_{1/b}\big).
\]
所以它严格为正。去掉前两个初等对数后，每个实端 \(g(x)=\log\Gamma(x)-\log\Gamma(1-x)\) 对应局部端的 \(2\log_p\Gamma_p(x)\)。两端在这些方向上都消去了原一次项。
