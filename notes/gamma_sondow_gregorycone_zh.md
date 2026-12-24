# Gregory 余项的正 Bernstein 表示

取
\[
 g_j=(-1)^{j-1}\int_0^1\binom uj du>0,\qquad G_n=\sum_{j=1}^n g_j/j.
\]
存在双次数 n 的非负有理 Bernstein 表示，其逐整数对数项全部消失，积分为 \(\gamma-G_n\)。因此[实数规划](gamma_sondow_balancecone_zh.md)满足
\[
 0<\gamma-B_n(1)\le\gamma-G_n\sim 1/(n\log^2 n).
\]

## Mellin 分解

先用有符号分子 \(1-x-\sum_{j=1}^n g_j(1-xy)^j\)。对角多项式
\[
 F_n(t)=1-\sum_{j=1}^n g_j(1-t)^j=\sum_{k=0}^n d_k t^k
\]
是对 \(t^u\) 在 \(u=0,\ldots,n\) 作 Newton 插值后对 \(0\le u\le1\) 积分的结果。故 \(d_k\) 是 Lagrange 基的积分，且
\[
 M_n(z)=\sum_{k=0}^n\frac{d_k}{(z+k)^2}-\frac1{z(z+1)}.
\]
记 \(D(z)=\prod_{k=0}^n(z+k)\)，\(D_k(z)=D(z)/(z+k)\)。对 \(1/(z+u)\) 插值，得
\[
 \sum_k\frac{d_k}{z+k}=\int_0^1\frac{1-D(-u)/D(z)}{z+u}du .
\]
取负导数并对 u 分部积分，端点项因 \(D(0)=D(-1)=0\) 消失，得到
\[
 D(z)^2M_n(z)
 =\int_0^1\frac{D(z)D'(-u)-D'(z)D(-u)}{z+u}du
 =\sum_{k=0}^n D_k(z)\int_0^1 D_k(-u)du.
\]
各积分之和为零，且除第零项外均为负。用 \(D_0-D_k=k\prod_{1\le l\le n,l\ne k}(z+l)\)，得
\[
 D(z)^2M_n(z)=\sum_{k=1}^n k a_{n,k}\!\!
 \prod_{\substack{1\le l\le n\\l\ne k}}(z+l),\qquad
 a_{n,k}=\int_0^1 u\!\!\prod_{\substack{1\le l\le n\\l\ne k}}(l-u)du>0 .
\]
每个乘积都能在 \(\phi_{2i}=(z)_i^2,\ \phi_{2i+1}=(z)_i(z)_{i+1}\) 上正展开。把因子从小到大乘入，用
\[
 (z+l)\phi_j=\phi_{j+1}+(l-\lfloor j/2\rfloor)\phi_j,
\]
第 r 个因子满足 \(l\ge r,\ j\le r-1\)。故其 Mellin 变换来自正 Bernstein 锥。部分分式唯一性保留全部形式系数。

## 余项

展开 \(t^u=(1-(1-t))^u\)，逐项取积分得
\(\gamma=\int_0^1(1-\int_0^1 t^u du)/(1-t)\,dt=\sum_{j\ge1}g_j/j\)。
由
\[
 g_j=j^{-1}\int_0^1 u\prod_{l=1}^{j-1}(1-u/l)du
 \sim 1/(j\log^2 j)
\]
可得所述余项。这里取 \(u=v/\log j\)，积由 \(e^{-uH_{j-1}}\) 控制并逐点趋于 \(e^{-v}\)，然后对尾和作积分比较。

## 上侧的显式正表示

记 \(p_n=\int_0^1\prod_{l=1}^n(1-u/l)du\)。则
\[
 0<-\,\gamma-B_n(-1)\le G_n+p_n/n-\gamma\sim 1/(n\log n).
\]
事实上用 \(p_n(1-xy)^n\) 减去上面的有符号分子。其 Mellin 分子为
\[
 p_n n! D'(z)-D(z)^2M_n(z)
 =\sum_{k=1}^n (p_n n!+a_{n,k})z
 \prod_{\substack{1\le l\le n\\l\ne k}}(z+l).
\]
这里 \(\sum a_{n,k}=p_n n!\)，由导数积分恒等式得到。每项从因子 z 开始仍能正展开。两侧都有显式有理系数表示，且 \(p_n\sim1/\log n\) 由同样的支配收敛得到。这个直接证明也给出了[实数规划误差](gamma_sondow_realrate_zh.md)的一条短证明。

[精确分数程序](check_gamma_sondow_gregorycone.py)对前 50 个 n 分别计算两个正展开，验证全部留数与有理项。\(n=50\) 时两个有理值的最简分母均有 286 个二进位。

## 两侧在全部充分大阶上的分母

对 \((n+2)/2<p<n\) 的任一奇素数，两侧有理数的最简分母都含 \(p^2\)。事实上 \(1-\sum g_j X^j\) 是 \(\sum_{j\ge0} X^j/(j+1)\) 的倒数。截断至 n，原级数只有 \(X^{p-1}/p\) 这一项非 p 整。将其移除后记作 U，倒数模 \(X^{n+1}\) 为
\(U^{-1}-X^{p-1}U^{-2}/p\)，故所有 \(g_j\) 的赋值至少 \(-1\)，而 \(p g_p\equiv-1\bmod p\)。只有 \(g_p/p\) 的赋值是 \(-2\)。又因 \(p_n=1-\sum_{j=1}^n g_j\)，故 \(p_n/n\) 不影响这一项。素数定理给出两侧最简分母的对数均至少 \((1-o(1))n\)，所以沿任何子列清分母后的误差都趋于无穷。[密度一的精细分析](gamma_cm_gregoryfullrate_zh.md)对下侧还有更强的结果。

## 固定短段组合与可自由修改的有理部分

若有理权重 \(w_k\) 支撑在 \([m,n]\)，总和为 1，且最小公分母 Q 的对数为 \(o(n)\)，其中 \(m\ge(1/2+\delta)n\)，则任取上下两侧的值 \(V_k\)，组合 \(\sum w_k V_k\) 的最简分母对数至少 \(2m-n-o(n)\)。因为对 \((n+2)/2<p<m,\ p\nmid Q\)，所有 \(p^2 V_k\equiv-1\bmod p\)，总质量保留这个共同剩余类。若权重非负且全部取同一侧，该分母下界排除了无理性证明所需的尺度。

若允许直接修改有理项，则 \(b\le A G_n,\ A>0\) 时总可以用 \(A\) 倍下侧表示加上 \(n(AG_n-b)(1-xy)^n\)，得到 \(A\gamma-b\) 的正有理表示。由[舍入定理](gamma_sondow_balancecone_zh.md)，在 b 为整数且与 \(AG_n\) 相差至少 \(C/n\) 时可以同次数改为整数表示。这种修改足以绕开上述素数平方条件。其剩余困难在于同时控制 \(AG_n-b\) 足够小。
