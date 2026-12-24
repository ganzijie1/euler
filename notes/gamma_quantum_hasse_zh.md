# 显式分解中的单位在特征 p 下联合代数独立

固定 \(p\ge5,\ h=(p-1)/2\)。令 \(U_1,\ldots,U_h\) 为[对数微分分解](gamma_quantum_dlogrank_zh.md)构造的整系数幂级数。则 \(\bar U_1,\ldots,\bar U_h\) 在 \(\mathbb F_p(X)\) 上联合代数独立。以下用到高阶导数的思想，可对照 [Kramer-Miller 对 Artin–Hasse 指数的研究](https://arxiv.org/abs/2404.06968)。

## 完备化内的逼近

在[有界 Laurent 域](gamma_quantum_gaussfield_zh.md)中取 H 的相对代数闭包，再取范数闭包 M。M 的剩余域中每个元素都在 \(k(X)\) 上代数，因为同一剩余类可以由代数元代表。

有 \(J=I(\rho X)\in M\)。只须取 \(K=\mathbb Q_p(\rho)\)，剩余域为 \(\mathbb F_p\)。记 \(A=J/\sigma J\in H,\ A\equiv1\bmod\rho\)。先用 1 逼近 J。若已有 H 上代数的有界 Laurent 级数 V 满足 \(J-V=\rho^n Z\)，\(\|Z\|\le1\)，则
\[
 Z-A\sigma Z=\rho^{-n}(A\sigma V-V).
\]
右边整且在 H 上代数。故约化后 \(\bar Z-\bar Z^p\) 在剩余有理函数域上代数，\(\bar Z\) 也代数。由[简单根提升](gamma_quantum_gaussfield_zh.md)，可取 H 上代数的整元素 W 提升 \(\bar Z\)，则 \(V+\rho^n W\) 将精度提高一阶，得证。

由有限 Fourier 投影，\(D\log U_d\) 是 \(1-J(\zeta X)^{-2}\) 的常数线性组合，其中 \(\zeta^h=1\)。故 \(D\log U_d\in M\)。导子 D 保持 M，因为它有界且在代数扩张上唯一延拓。对每个整数 \(j\ge0\)，
\[
 \frac{\binom Dj U_d}{U_d}\in M.
\]
这由求导递推得到，且比值的系数整，因为算子在 \(X^n\) 上的乘数为 \(\binom nj\)。因此约化后每个 Hasse 导数与原函数的比值都在 \(\mathbb F_p(X)\) 上代数。这里 \(\binom Dj=X^j\partial^{[j]}\)，\(\partial^{[j]}\) 表示代入 \(X+T\) 后取 T 的 j 次系数。
## 最短关系

设 E 是 \(\mathbb F_p((X))\) 中在 \(\mathbb F_p(X)\) 上代数的元素所成的域。E 在全部 Hasse 导数下封闭。事实上这些代数元可分，将 \(X+T\) 代入最小多项式即可逐次解出所有导数。

若 \(\bar U_d\) 满足代数关系，取 E 系数项数最少的关系，除以其中一项，使常数项为 1，允许负指数。对每个 \(j\ge1\) 取第 j 个 Hasse 导数，常数项消失。其余每个带系数单项式的导数仍是该项乘 E 的元素，因为代入 \(X+T\) 后除以原项得到 \(E[[T]]\) 中的单位。故由最短性，每个单项式连同其系数的全部正阶导数都为零。这样的 Laurent 级数必为常数，因任意非零整数次幂总有某个正阶二项式系数模 p 非零。因此存在不全为零的整数 \(m_d\)，使
\(\prod_d\bar U_d^{m_d}\in E\)。

然而若此乘积代数，令 \(V=\prod_d U_d^{m_d}\)。按[代数约化检验](gamma_quantum_gaussfield_zh.md)，\(\lim_k\mathcal C^k D\log V\) 若存在必在 H 上代数。由 \(D\log U_d=\rho^{-d}\) 乘以 \(1-J^{-2}\) 的次数模 h 等于 d 的分量，该极限存在，并为
\[
 \sum_{d=1}^h m_d\rho^{-d}\operatorname{pr}_d(1-W),\qquad
 W=\lim_k\mathcal C^kJ^{-2}.
\]
将投影写成有限 Fourier 和，因 \(m_d\) 不全为零，至少一个 \(W(\zeta X)\) 的系数非零。这与[不同旋转的线性无关性](gamma_quantum_dlogsharp_zh.md)矛盾。
