# 整数与半整数上的 Gamma 高阶导数合计至多一个代数值例外

以下使用[端点矩的秩](gamma_iterated_rank_zh.md)所列的奇数 ζ 独立性，并额外采用[对数与多重 ζ 的联合独立性推导](gamma_dwork_mzv_zh.md)。联合推导依赖 [OpenAI 的周期轨道界](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)与[奇数 ζ 论文](https://raw.githubusercontent.com/openai/math/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex)的稠密性结果。

**条件命题。** 在全部 \(a\in\tfrac12\mathbb Z_{>0}\)、\(n\ge2\) 中，至多一个有序对使 \(\Gamma^{(n)}(a)\) 代数。若这一例外存在，则 \(\gamma\) 超越。

令 \(F=\overline{\mathbb Q}(\pi,\zeta(3),\zeta(5),\ldots)\)。按上述前提，\(\log2\) 在 \(F\) 上超越。在整数点发生代数值时，由[整数点论证](gamma_iterated_rank_zh.md)，\(X=-\gamma\) 在 \(F\) 上代数。半整数点用
\[
 Y=-\gamma-2\log2,\qquad
 \frac{\Gamma(1/2+s)}{\sqrt\pi}=\exp\left(Ys+
 \sum_{j\ge2}\frac{(-1)^j(2^j-1)\zeta(j)}j s^j\right)
\]
及从 \(1/2\) 向右平移的乘积公式。该展开直接由倍乘公式得到。对应代数值使 \(Y\) 在 \(F\) 上代数，因为每个正阶系数都是首项系数非零的 \(Y\) 多项式。两类不能同时出现，否则 \(X-Y=2\log2\) 在 \(F\) 上代数。半整数点的代数值还迫使 \(X\) 在 \(F\) 上超越。

## 同一半整数序列内部

记 \(B_n(Y)\) 为上述指数级数的系数。若 \(\Gamma^{(n)}(k+1/2)\) 代数，则
\[
 B_n(Y)+u_k B_{n-1}(Y)+\sum_{j=0}^{n-2}b_{k,n,j}B_j(Y)
 =d/\sqrt{\pi},\qquad u_k=\sum_{j=0}^{k-1}(j+1/2)^{-1},
\]
其中 \(b_{k,n,j}\) 有理，\(d\) 代数。若 \(Y\) 代数，右侧乘回 \(\sqrt\pi\) 后，偶阶的 \(\pi^{n+1/2}\) 或奇阶的 \(\sqrt\pi\zeta(n)\) 都无法消去。以下设 \(Y\) 超越。

若有两式且最高阶相同，因 \(u_k\) 严格递增，作差并归一得到低一阶的式子，右端仍为代数数除以 \(\sqrt\pi\)。现设较高阶为 \(n\)。若 \(n=2\)，低阶给出 \(Y=d_1/\sqrt\pi+c_1\)，代入二阶式，\(\pi^2\) 系数为 \(\tfrac32\zeta(2)/\pi^2=1/4\)，无其他同次项，矛盾。

若 \(n\ge3\)，取奇数 \(m\) 使 \(n=m\) 或 \(m+1\)，将前文消元中的低阶域扩充为
\(\overline{\mathbb Q}(\sqrt\pi,\zeta(3),\ldots,\zeta(m-2))\)，只含低阶奇数 ζ。取 \(Z=-(2^m-1)\zeta(m)/m\)。在第 \(m,m+1\) 阶，\(Z\) 系数仍为 \(1,Y\)。低阶式的阶数小于 \(m\) 时迫使 \(Y\) 在低阶域上代数，高阶式即与 \(Z\) 的超越性矛盾。若两阶恰为 \(m,m+1\)，消去 \(Z\) 后最高系数仍为 \(1/(m+1)!-1/m!\)，同样矛盾。

## 一阶的准确范围

半整数点的一阶导数也可并入上面的例外计数。若一阶代数，则 \(Y=d/\sqrt\pi-u_k\)，这已经迫使 \(X\) 在 \(F\) 上超越。两个不同 \(k\) 不能同时满足，因为非零有理数 \(u_k-u_{k'}\) 乘 \(\sqrt\pi\) 超越。它和高阶的互斥由上面的消元直接给出。

在整数点，一阶关系全部归结为 \(X\) 代数。所以同一前提下只有三种可能。

1. \(\gamma\) 代数。所有正整数点一阶导数均代数，其余正整数点高阶导数和半整数点的全部正阶导数均超越。
2. \(\gamma\) 超越，全部正整数和正半整数点的正阶导数中恰有一个代数值。
3. \(\gamma\) 超越，上述正阶导数全部超越。

第一种情形包含 \(\gamma\) 有理的可能。为了排除有理数，还需要能区别第一种情形内部各候选值的论据，或整体排除第一种情形。
