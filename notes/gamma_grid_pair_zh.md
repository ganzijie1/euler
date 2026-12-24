# 相邻两个方形网格的消去

沿用[网格公分母](gamma_grid_block_zh.md)的记号。取 \(k\ge2,\ m=p^k,\ p>8a+8\)，其中 \(a\ge1\)，\(p\) 为素数。令
\[
 L_r=am+r,\quad B_r=-m^2D_{L_r}^2 R_{L_r},\qquad r=1,2.
\]
写 \(A=-4,\ B=2^{2L_2}\)，并令
\[
 C_a=\sum_{u=1}^a c_u^2/u^2,\qquad
 E_a=\sum_{2u\le a}c_uc_{2u}/(2u^2).
\]
则有局部整数同余
\[
 B_2-(A+B)^2 B_1\equiv 2AB(C_a-E_a)\pmod p .
\]
左边两项各自允许有一阶极点。右侧 \(C_a-E_a>0\)，由 Cauchy 不等式和截去第一个坐标后平方和严格减小得到。分母整除 \(\operatorname{lcm}(1,\dots,a)^2\)，故其分子的对数为 \(O(a)\)。

## 保留一层额外精度

在 \(B_r\) 中，单指标项 \(H_i,H_j\) 经 \(m^2\) 缩放后为零模 \(p\)，半单位修正项亦如此。把 \(m^2 H_{ij}\) 换成 \(H_{\lfloor ij/m^2\rfloor}\)，误差属于 \(p\mathbb Z_{(p)}\)。后者赋值至少为 \(-1\)，所以需要权重模 \(p^2\)。

置 \(d=m/p\)。由模 \(p\) 的 Frobenius 同余再取 \(p\) 次幂，
\[
 (1+X)^{2am+2r}\equiv(1+X^d)^{2ap}(1+X)^{2r}\pmod{p^2}.
\]
仅需考虑 \(i=ld+t,\ |t|\le r,\ 0\le l\le ap\)。\(l=0\) 时 \(ij<m^2\)，无贡献。令
\[
 b_l=(-1)^{ap-l}\binom{2ap}{ap-l},\quad
 f_r(t)=(-1)^{r-t}\binom{2r}{r-t}t^{2L_r}.
\]
在每一组固定 \(l\) 中，权重为 \(b_l(-1)^{r-t}\binom{2r}{r-t}(ld+t)^{2L_r}\) 模 \(p^2\)。对 \(t,-t\) 求和后线性项相消，\(d^2\) 为 \(p^2\) 的倍数。因此组权重和为 \(b_l\sum_t f_r(t)\) 模 \(p^2\)，两种 \(r\) 的和因子分别为 \(2,2(A+B)\)。

若 \(p\nmid l\)，则 \(p\mid b_l\)。两个这样的组相乘已无贡献。一个这样的组与另一个指标 \(vm+s\) 匹配时，\(ij/m^2\) 与 \(lv/p\) 相差至多 \(4a/m+4/m^2<1/p\)，而 \(1\le v\le a<p\)。故向下取整独立于 \(t,s\)，这部分在差中消失。
## 整数边界的贡献

剩下 \(i=um+t,\ j=vm+s\)，其中 \(1\le u,v\le a\)。先把调和数统一写成 \(h_{uv}\) 加修正项。共同部分由组权重和完全消去模 \(p\)，因为即使 \(h_{uv}\) 有一阶极点，组权重和也已精确到模 \(p^2\)。

修正项为 \(\pm 1/(2uv)\)，只需权重模 \(p\)，故 \(b_{up}\) 可换成 \((-1)^a c_u\)。当 \(us+vt\ne0\) 时符号为该线性式的符号，反射 \((t,s)\mapsto(-t,-s)\) 后相消。当线性式为零且权重非零时，\(ts<0\)，两项都取负号。对 \(r=1\) 仅在 \(u=v\) 时有贡献，合计 \(-C_a\)。对 \(r=2\)，绝对值相等的偏移贡献 \(-(A^2+B^2)C_a\)，不同的偏移贡献 \(-2AB E_a\)。相减得所述公式。

## 公分母

对每个固定 \(k\ge2\)，取
\[
 N^{1/(k+1)+\epsilon}<p\le N^{1/k-\epsilon},\qquad
 \beta N\le ap^k\le N-2 .
\]
此时 \(p/a\to\infty\)。若右侧非零，至少一个 \(B_r\) 的赋值不大于零，故公分母中该素数的指数至少为 \(4\beta N/p\)。如[前文](gamma_grid_block_zh.md)，在二进区间 \(P<p\le2P\) 内对所有可用的 \(a\) 都使右侧消失的素数满足
\[
 \sum_{p\ {\rm 例外}}\frac{N\log p}{p^k}\ll_\beta (N/P^k)^2,\qquad
 \sum_{p\ {\rm 例外}}\frac{\log p}p\ll_{\beta,k}\frac{N}{P^{k+1}}=o(1).
\]
最后一界按几何级数求和仍趋零。加上 \(k=1\) 时前文给出的 \(4/3\)，得到
\[
 \liminf_{N\to\infty}
 \frac{\log\operatorname{lcm}_{\rho N\le L\le N}q_L}{N\log N}
 \ge \frac43+4\sum_{k=2}^\infty\left(\frac1k-\frac1{k+1}\right)
 =\frac{10}{3}.
\]


