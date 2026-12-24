# 全正端点行列式与有限处数据可以共存

固定任意有限阶 \(J\)。可选 \(q\in\mathbb Q\cap(1,2\gamma)\) 任意接近 \(2\gamma\)，构造有理系数级数
\[
 \widetilde X=w\sum_{j\ge0}\widetilde m_j w^j
\]
满足以下性质。

* 前 \(J+1\) 个矩与 \(X_q\) 相同，\(\widetilde m_0=1\)。全部 \(\widetilde D_n,\widetilde E_n\) 严格正，沿用[端点符号](gamma_quantum_pick_endpoint_sign_zh.md)中的记号。
* \(\widetilde X-X_{2\gamma}\) 在某个半径大于 1 的复圆盘解析，因此临界点的奇性保留。
* \(\widetilde X-X_q\) 在每个固定素数处是整函数，且 \(j!(\widetilde m_j-m_j(q))\in\mathbb Z\) 对所有 \(j\) 成立。
* 参数分母处的两列行列式赋值、好素数处的关键次数同余、公分母主项、逐层扩张次数和 Padé 分母下界都保留。

## 构造

选择临界测度 \(\nu_c\) 的一个内部小区间 \([\alpha,b]\)，密度下界为 \(\epsilon>0\)。令 \(l=b-\alpha\)。使用[逐项插值](gamma_quantum_pick_gluing_zh.md)中的缩放 Legendre 多项式 \(P_j\) 和步长
\[
 h_j=\frac1{j!}\prod_{p\le\log j}p^{\lfloor j\sqrt{\log j}/p\rfloor}.
\]
从充分大的 \(j_0>J+1\) 起，将当前第 \(j\) 个矩移至 \(m_j(q)+h_j\mathbb Z\) 的最近点。只须加密度 \(\lambda_jP_j\)，其中
\[
 |\lambda_j|\le h_j(2j+1)\binom{2j}j/(2l^{j+1}).
\]
这不会改变低阶矩。因 \(\log h_j=-(1+o(1))j\log j\)，先选 \(j_0\) 使尾部上界总和小于 \(\epsilon/4\)。前 \(j_0\) 个矩直接指定为 \(m_j(q)\)，所需的有限组系数由可逆三角系统给出，随 \(q\to c\) 趋零。故可先作此有限调整且总范数小于 \(\epsilon/4\)，再逐项处理尾部。

所得测度仍在 \([0,1]\) 上正且有无限支撑，误差相对于临界矩为 \(O(b^j)\)。相对于 \(q\) 处矩的误差在固定素数处赋值除以 \(j\) 趋于无穷。两种收敛结论分别来自这两个估计。

## 逐项比较

对 \(p\mid\operatorname{den}(q)\)，归一化矩 \(j!(-q^2)^{-j}\widetilde m_j\) 与原矩模 \(p\) 相同，因为 \(j>0\) 时差的赋值至少 \(2jv_p(\operatorname{den}(q))\)。故两列行列式的二项式矩阵约化都不变。

对好素数 \(p\ge5\)，误差的赋值加 \(3j/p\) 至少为 \(3j/p-v_p(j!)>0\)（\(j>0\)）。故 \(j=mp\) 时[关键次数同余](gamma_quantum_pick_height_zh.md)不变，且公分母的上下界同时保留。[截断乘法](gamma_quantum_pick_toeplitz_zh.md)中的约化完全相同，因此 \(3/4\) 的下界也成立。

对[有限层](gamma_quantum_pick_tower_zh.md)的任一基域 \(K_k\)，误差已经在基域内，故 \(K_k(\widetilde X)=K_k(X_q)\)，各分支同时加上同一误差。即使加入对数导数和其导数，两个三元组生成的域也相同，因为都等于由原函数及前两阶导数生成的域，误差各阶导数仍在基域内。开盘的超越次数也保留。

## 不能保留的条件

原 \(X_q\) 在正轴 1 以前有奇点，\(\widetilde X\) 在开单位盘解析。二者必不相同，所以唯一决定原级数的贝塞尔递推一定在某阶失效。并且对数导数的差不能与函数值的差一样落在第一层基域，见[联合坐标的刚性](gamma_quantum_pick_joint_zh.md)。这说明只比较生成域、行列式赋值及实端正性会丢失必要的信息。

## 仅用第一层的一项识别改动

写 \(\Delta=(\widetilde X-X_q)/w=\delta w^j+\cdots,\ \delta\in\mathbb Q^\times,\ j\ge1\)，令 \(Y=X_q/w\)。对所有充分大的素数 \(p\)，有
\[
 p^3[w^{p+j}](D\log\widetilde X-D\log X_q)
 \equiv -2j\delta\pmod p .
\]
事实上 \(\Delta_i\) 对 \(i<p\) 为 \(p\) 整数，对 \(p\le i\le p+j\) 赋值至少为 \(-1\)。\(Y^{-1}\) 在 \(p\) 次以前整，在第 \(p\) 次乘 \(p^3\) 后约化为 \(-2\)。故 \(V=\Delta/Y\) 在第 \(p+j\) 次乘 \(p^3\) 后约化为 \(-2\delta\)。在 \(\log(1+V)\) 的第 \(k\ge2\) 次幂贡献中，每个指标最多为 \(p\)，至多一个达到 \(p\)，赋值至少为 \(-1\)。又 \(k\le p+j<2p\)，除以 \(k\) 后赋值至少为 \(-2\)。求导即得。

因此若两个坐标的系数差在 \(w^n\) 次都具有 \(1/n!\) 允许的分母，即使只要求在同一无穷素数集上逐素数满足，且首项一致，也足以强迫相等。这里对 \(X\) 的差用 \((n-1)!\) 清分母，或改用 \(n!\) 并注意在 \(i=p-1\) 也可能有一次分母，两个这样的指标之和已超过 \(p+j\)。

## 对数导数误差的全部关键次数

在本构造中，令 \(E=D\log\widetilde X-D\log X_q\)。更一般地，对任意 \(j!\Delta_j\in\mathbb Z\) 逐项成立且首个改动为 \(\delta w^j\) 的序列，对充分大的 \(p\) 和一切 \(m\ge1\) 有
\[
 p^{3m}m![w^{mp+j}]E\equiv j\delta(-2)^m\pmod p .
\]
为证此式，使用[带参数的展开](gamma_quantum_pick_polynomial_height_zh.md)中 \(B\) 替换 \(g_p\)，令 \(Y_B=X_B/w\)。其倒数在 \(w^s b^r/r!\) 基底中系数赋值至少为 \(-11s/(4p)\)，这里 \(b=B w^p\)。这是因为 \(w^0\) 部分为常数项等于 1 的带除幂级数，在该环内可递推求逆。对 \(\Delta\) 同样成立，由 \(v_p(s!)\le s/(p-1)\) 即得。写
\[
 E_B=\frac{D(\Delta/Y_B)}{1+\Delta/Y_B}.
\]
求导、乘法、对常数项为 1 的级数求逆都保留估计。代回 \(B=g_p\) 后，次数 \(mp+j\) 中 \(r<m\) 各项经缩放消失，理由同前文。余次 \(s=j\) 时，\(\Delta\) 只能取首项，\(Y_B\) 只能取余次零项，后者模 \(p\) 为 \(\exp(b)\)。所以余次 \(j\) 的约化等于 \(j\delta\exp(-b)\)，给出断言。

于是对 \(E\) 的前 \(N\) 次系数公分母也有 \(\log L_N(E)=3N\log N+O(N)\)。下界取 \(m=\lfloor(N-j)/p\rfloor\)，上界直接使用上述加权估计与 \(v_p(g_p)=-3\)。对有限多个例外素数，由原点的正收敛半径控制。误差在第一个坐标上可以对所有素数都整函数化，第二个坐标仍然承受完整的公分母主项。
