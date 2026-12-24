# 贝塞尔函数在 Gauss 范数完备化上的超越性

沿用[对数微分项数](gamma_quantum_dlogrank_zh.md)的有限扩域 K，\(h=(p-1)/2,\ \rho^h=p\)。在有界 Laurent 域 \(\mathscr A_K\) 内取 \(K(X)\) 的 Gauss 完备化 H，其剩余域是 \(k(X)\)，k 为 K 的剩余域。令
\[
 J=I(\rho X)=\sum_{n\ge0} b_n X^n,\qquad
 \sigma V=V(X^p),\qquad \mathcal C V=\sum_n [X^{pn}]V\,X^n .
\]
则 \(J\) 在 H 上超越，而且 \(\lim_{j\to\infty}\mathcal C^j J^{-2}\) 在范数下存在，并在 H 上超越。

## 相邻两层之商

先证明 \(A=J/\sigma J\in K\langle X\rangle\)。写
\[
 f_r(n)=b_{pn+r}/b_n=
 \frac{\rho^r}{\big(\prod_{1\le j\le pn+r,\ p\nmid j}j\big)^2},
 \quad 0\le r<p.
\]
这些比值延拓为 \(\mathbb Z_p\) 上的连续函数。事实上 n 增加 \(p^j\) 后，新添的单位乘积包括模 \(p^{j+1}\) 的完整单位剩余系，平方模该幂为 1。并有 \(f_0\equiv1\)，\(f_r\equiv0\ (r>0)\) 模 K 的极大理想。

对任意整值连续函数 g 令
\[
 Z_g=\frac{\sum_n g(n)b_n X^n}{J},\quad
 S_g=\sum_{r=0}^{p-1}X^r\sigma Z_{g(p\,\cdot+r)f_r}.
\]
则 \(S_1=A,\ Z_g=S_g/S_1\)。每个 \(Z_g\) 的系数均整。取 K 的一致化元 \(\varpi\)，归纳证明模 \(\varpi^N\) 时所有 \(Z_g\) 都是多项式。对 \(N=1\) 用 \(J\equiv1\)。设前一精度成立，因为 \(f_r-\mathbf1_{r=0}\) 都能提出一个 \(\varpi\)，本精度下 \(S_1\) 是模 \(\varpi\) 等于 1 的多项式，逆亦为多项式，而且
\[
 S_g\equiv\sigma Z_{g(p\,\cdot)}+\text{多项式}\pmod{\varpi^N}.
\]
反复应用此式和 \(Z_g=S_g/S_1\)，连续性使 \(g(p^j\,\cdot)\) 在固定精度下最终恒定，归纳完成。故 A 在闭圆盘收敛。
## 超越性

假如 J 在 H 上代数，取其次为 N 的首一最小多项式 P。多项式 \(A^N(\sigma P)(T/A)\) 也首一且在 J 处为零，这里 \(\sigma\) 只作用于系数。因为 \(\sigma H\subset H\)，两多项式必相等。常数项 \(W\ne0\) 满足 \(W=A^N\sigma W\)，故 \(J^N/W\) 被 \(\sigma\) 固定。从 Laurent 系数可知它是常数。所以 \(J^N\in H\)，进而 \(\log J=N^{-1}\log(J^N)\in H\)。

但 \(\rho^{-1}\log J\) 的约化是 \(\sum_{i\ge0}X^{p^i}\)。这是由数位赋值及 \(l/h-v_p(l)>1/h\ (l\ge2)\) 得到的。它不在 \(k(X)\)，因为 \(Y-Y^p=X\) 无有理解。这就证明了 J 的超越性。

## 抽取系数后仍然超越

[系数同余 (2)](gamma_quantum_productradius_zh.md)给出
\[
 \|\mathcal C^{j+1}J^{-2}-\mathcal C^j J^{-2}\|\le p^{-j-1}.
\]
故存在极限 W，且常数项为 1。另一方面，令 \(V_0=1,\ V_{j+1}=\mathcal C(V_j A^{-2})\)。由于 \(\mathcal C(U\,\sigma V)=(\mathcal C U)V\)，有
\[
 \mathcal C^j J^{-2}=V_j J^{-2}.
\]
所有 \(V_j\) 都在闭圆盘收敛，因为 A 是该圆盘解析单位。所以 \(V_j\) 的范数极限 \(WJ^2\) 也在闭圆盘收敛，属于 H 且不为零。因此 W 在 H 上超越。
## 代数单位的约化也不能给出分解

在[对数微分分解](gamma_quantum_dlogrank_zh.md)中，不可能使所有 U 归一化后的约化都在 \(k(X)\) 上代数。特别地，若各 U 本身在 H 上代数，必有矛盾。

取 f 使 \(q=p^f=|k|\)，令 E 为 \(k(X)\) 加入有限多个这样的约化所得的域，包含于 \(k((X))\)。这个有限扩张可分。事实上 \(X\) 在 \(k((X))\) 中没有 p 次根，且 \(k(X)^{1/p}=k(X^{1/p})\)，故与 E 线性无交。取 E 的一个本原生成元，提升最小多项式并用简单根提升，在 \(\mathscr A_K\) 中得到有限扩张 \(H'\supset H\)，次数等于 \([E:k(X)]\)，剩余域恰为 E。此处次数下界由剩余域给出，上界由所用的首一多项式给出。

有 \(\sigma^f H'\subset H'\)。对上述提升根施加 \(\sigma^f\)，其约化为原剩余类的 q 次幂，已在 E 中，变换后的多项式也有系数在 H。故在 \(H'\) 中可作同一简单根提升，唯一性给出结论。同时
\[
 H'=\bigoplus_{j=0}^{q-1} X^j \sigma^f H'.
\]
线上独立性由 Laurent 级数次数模 q 的分组得到。维数由 \([H:\sigma^f H]=q\) 和塔式公式给出，前一个等式由有理函数按次数分解再完备化即可。因此 \(\mathcal C^f H'\subset H'\)。

每个归一化后的 U 与 \(H'\) 内的一个单位之比具有有界对数。单项式归一化至多给对数导数增添常数。又 \(DH'\subset H'\)，因为 D 在 H 上连续且有限扩张可分。因此若分解存在，则 \(1-J^{-2}=V+DB\)，其中 \(V\in H',\ B\in\mathscr A_K\)。施行 \(\mathcal C^{fj}\) 后，\(DB\) 的像范数至多为 \(p^{-fj}\|B\|\)，故趋零。因 \(H'\) 完备闭合，W 属于 \(H'\)，与上面的超越性矛盾。
