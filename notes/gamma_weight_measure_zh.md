# Gamma 权重的实积分和局部积分

取 \(p\ge5\)，\(c\ge2,\ p\nmid c\)，\(N=p^m\)，素数 \(p\) 固定。令
\[
 W_c(x)=\frac{\{cx\}-x}{c-1}
 =x-\frac{\lfloor cx\rfloor}{c-1}\quad(0<x<1).
\]
这是[权重导子](gamma_weight_tangent_zh.md)在分母为 \(N\) 的点上的乘子。另令 \(B(x)=x-1/2,\ \mu_c(x)=\lfloor cx\rfloor-(c-1)/2\)，则 \(W_c=B-\mu_c/(c-1)\)。后面的积分计算不依赖权重独立性猜想。记 \(\rho=1-1/p\)，求和星号表示 \(1\le a<N,\ p\nmid a\)。

## 实端

在 \(z=0\) 的复邻域中，
\[
 \lim_{m\to\infty}\sum_a^* W_c(a/N)a^{-1}(a/N)^z
 =\rho\left(\frac{1}{1+z}
 -\frac{1}{c-1}\sum_{j=1}^{c-1}\frac{1-(j/c)^z}{z}\right).
\]
因为被积函数在 \(x<1/c\) 为 \(x^z\)，可对 \(\Re z>-1\) 局部一致地用 Riemann 和，减掉 \(p\) 的倍数。特别地，值和一阶导数除以 \(\rho\) 后分别为
\[
 1-\log c+\frac{\log((c-1)!)}{c-1},\qquad
 -1+\frac1{2(c-1)}\sum_{j=1}^{c-1}\log^2(j/c).
\]

## 局部端

令 \(L=\log_p c,\ \langle a\rangle^z=\exp_p(z\log_p a)\)。取[局部单位平均](gamma_zeta_units_zh.md)中的 \(Z_p(z)\)。则在零点附近
\[
 \lim_{m\to\infty}\sum_a^* W_c(a/N)a^{-1}\langle a\rangle^z
 =\rho\,Z_p(z)\left(1-\frac c{c-1}\frac{1-e^{-Lz}}z\right).
\]
此处若把实公式的 \(a/N\) 也放入局部对数，因 \(\log_p N=0\) 得到相同表达式。

证明取 \(b_a=ca-N\lfloor ca/N\rfloor\)，依次置换全部单位代表。令 \(j_a=\lfloor ca/N\rfloor\)，则
\[
 \langle b_a\rangle^z=e^{Lz}\langle a\rangle^z
 (1-Nj_a/(ca))^z.
\]
求和，在 \(p\) 进单位盘中展开到一次并除以 \(Nz/c\)，得到
\[
 \sum_a^* j_a a^{-1}\langle a\rangle^z
 =c\frac{1-e^{-Lz}}z\frac1N\sum_a^*\langle a\rangle^z+O_p(p^{-m}).
\]
余项表示系数的 Gauss 范数界，因为 \(\binom zh/z\) 的系数赋值至少为 \(-v_p(h!)\)，而 \(N^{h-1}\) 对 \(h\ge2\) 足够。取差即得公式。其值及一阶导数除以 \(\rho\) 后为
\[
 1-\frac c{c-1}L,\qquad
 -\gamma_p\left(1-\frac c{c-1}L\right)+\frac{cL^2}{2(c-1)}.
\]
因此相同的权重在实端消去零点附近的调和发散，局部端的一阶项却保留 \(\gamma_p\)。

## 同一串有理数在实端消失、在局部端非零

取 \(p\ge7\)，令 \(u_c\) 依次为 \(19,-11,-7,1,4\)，下标 \(c=2,\ldots,6\)。有
\[
 \sum_c u_c(c-1)=0,\qquad
 \prod_c\left(\frac{c^{c-1}}{(c-1)!}\right)^{u_c}=1.
\]
因此有理数
\[
 T_m=\sum_a^*\frac1a\sum_c u_c\lfloor ca/p^m\rfloor
\]
在实数中趋于零，且误差为 \(O_c(p^{-m})\)，因为各阶跃函数除以 \(x\) 后仍为有界变差函数。局部则有
\[
 \lim_{m\to\infty}T_m=\rho\log_p(2^6\,3^{-9}\,5^5)\ne0 .
\]
最后一步用到正有理 \(p\) 单位中只有 1 的局部对数为零。这一差异在求导之前就存在。
