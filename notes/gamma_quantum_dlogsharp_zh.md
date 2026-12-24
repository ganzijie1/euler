# 至少一半剩余类数目的超越单位

取 \(p\ge5,\ h=(p-1)/2,\ \rho^h=p\)，沿用[Gauss 完备化](gamma_quantum_gaussfield_zh.md)记号。对任何分解
\[
 1-J^{-2}=DB+\sum_i c_i D\log U_i
\]
其中 \(B,U_i\in\mathscr A_K,\ U_i\ne0,\ c_i\in K\)，至少 h 个 \(U_i\) 的归一化约化在 \(k(X)\) 上超越。这给出[项数定理](gamma_quantum_dlogrank_zh.md)的加强，且其上界构造表明数目最优。

## 不同旋转的线性无关性

令 \(\zeta\) 取遍 K 中的 h 次单位根，记 \(J_\zeta=J(\zeta X)\)，\(A_\zeta=J_\zeta/\sigma J_\zeta\)。由于 \(p\equiv1\bmod h\)，旋转与 \(\sigma\) 可交换。故 \(A_\zeta\in H\)。对不同 \(\zeta,\xi\)，商 \(J_\zeta/J_\xi\) 在 H 上超越。事实上它和单个 J 一样满足一阶乘法差分方程，若代数，则由[最小多项式论证](gamma_quantum_gaussfield_zh.md)有某个正整数次幂属于 H。其对数除以 \(\rho\) 后约化为
\[
 (\bar\zeta-\bar\xi)\sum_{j\ge0} X^{p^j},
\]
这里对幂取对数后先除以相应的正整数。该约化不可能是有理函数。

因此 \(1,J_\zeta^{-2}\) 在 \(\mathscr A_K\) 内 H 的相对代数闭包上联合线性无关。若有最短关系，令一个非零项系数为 1，施行 \(\sigma\) 后再把同一位置系数归一。两条关系必须相同，否则相减得到更短关系。由此每两个非零项连同其系数的比值被 \(\sigma\) 固定，因而是 K 中常数，与上述商的超越性矛盾。此处用到 \(\sigma\) 将 H 上的代数元送到 H 上的代数元。

设 \(W=\lim_j\mathcal C^jJ^{-2}\)。由 \(WJ^2\in H^\times\)，同样的独立性适用于 \(1,W(\zeta X)\)。
## 取系数域上的线性投影

记 \(K_0\) 是 K 的最大非分歧子域。若归一化约化超越的项少于 h，取 \(K_0\) 线性映射 \(\ell:K\to K_0\) 消去这些项的系数 \(c_i\)，但不在 \(K_0(\rho)\) 上恒为零。这可行是因为 \(1,\rho,\ldots,\rho^{h-1}\) 的赋值模整数互异。

对每个 U 的归一化约化，选系数在 \(K_0\) 中的提升 V。若约化代数，按照[简单根提升](gamma_quantum_gaussfield_zh.md)可在 \(K_0(X)\) 的 Gauss 完备化的有限扩张内选取这样的 V。若约化超越，则逐项提升即可。除去单项式与有界对数后，每个 \(D\log V\) 都有 \(K_0\) 系数。于是逐项施行 \(\ell\)，再取 \(\mathcal C^{fj}\) 的极限，得 \(\ell(1-W)\) 在 H 上代数。这里用了 \(\ell\) 在有限维空间上连续，所有剩下的代数提升都可以放在一个对 \(\mathcal C^f\) 稳定的有限扩张内。

而 W 的第 n 个系数属于 \(\rho^n\mathbb Q_p\)，因为抽取系数时 \(p\equiv1\bmod h\)。所以 \(\ell(W)\) 是各 \(W(\zeta X)\) 的常数线性组合，即对模 h 的周期序列 \(\ell(\rho^n)/\rho^n\) 作有限 Fourier 展开。组合系数并非全零，和前一节的独立性矛盾。
