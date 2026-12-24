# 加入全部多重 ζ 值后，单个素数的 Gamma 商能检测什么

下面是采用两份预印本结论的条件推导。联合结论和 Gamma 商应用由这里推得，未核验两篇预印本的完整证明。

## 素数对数在多重 ζ 值域上的独立性

记 \(K=\overline{\mathbb Q}(\pi,\mathrm{MZV})\)，只需取收敛的多重 ζ 值。若采用下文引用的比较与稠密性结论，则所有素数的实对数 \(L_r=\log r\) 在 \(K\) 上代数独立。

证明只需同时取有限个素数 \(S\) 和有限权重上界 \(N\)。使用 [OpenAI 奇数 ζ 值预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex) 的截断路径系统 \(V_N\) 与 Tate 直线。其比较矩阵及逆矩阵的条目生成的域包含所需的多重 ζ 值和 \(\pi\)。按文中 From extension classes to density 一节，二进 Galois 闭包是 \(H_N\)，在有限扩域后不变。它对分圆环面的核为幺幂群 \(U\)。该节用到的关键性质是 \(U^{\rm ab}\) 的字符都是 \(\mathbb Q(n)\) 且 \(n\ge3\)。

作直和加入相对同调
\[
 B_r=H_1(\mathbb G_m,\{1,r\}),\qquad r\in S .
\]
这与[对数路径的比较](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)相同。取正实路径和正向小圈作基。二进作用在路径上加 Kummer 余循环乘小圈，在小圈上是分圆特征。对分圆特征的核取限制后，平移部分在 \(A=\mathbb Q_2(1)^S\) 中稠密。事实上各余循环的线性独立性可对有理数模 \(2^m\) 次幂的类逐一取素数赋值证明。限制到分圆核及有限指数子群仍独立，详见[轨道的维数](gamma_tangent_kummer_zh.md)。加法像因此包含一组基的整数线性组合。

取共同定义域并作有限扩张，使联合闭包 \(D\) 连通。它在 \(H_N\) 上满射，故 \(D\) 到分圆环面的核 \(J\subset U_{\mathbb Q_2}\times A\) 在两个因子上均满射。设 \(W=J\cap A\)。若 \(W\ne A\)，由 \(J\) 给出的图像得到满射
\[
 U_{\mathbb Q_2}^{\rm ab}\longrightarrow A/W .
\]
具体地，为 \(u\) 选取 \((u,a)\in J\)，送到 \(a\bmod W\)。这是代数群商映射，且由 \(D\) 共轭可知它与环面作用相容。右侧只有字符 \(\mathbb Q_2(1)\)，矛盾。因此联合闭包含有独立作用于各条路径并固定整个 \(V_N\) 的全部平移。

直和仍有相容呈示。按[比较论文定理 7.3](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)及奇数 ζ 值论文 Injectivity of the period map 一节的行列式清分母步骤，复比较矩阵上的代数关系在这些平移下保持。积分 \(du/u\) 把路径平移变为 \(L_r\mapsto L_r+2\pi i t_r\)，其中各 \(t_r\in\mathbb C\) 任意。将关系式的系数先用比较矩阵表示并清分母，平移时系数不动，故每个系数都为零。

## 全阶 Taylor 系数

固定素数 \(p\ge5\)，取[分类](gamma_dwork_classification_zh.md)中的全部商 \(R\)。设
\[
 X_r=L_r/(r-1),\qquad Y_p=\gamma+X_p,\qquad F_p=K(X_r:r\ne p).
\]
则在复数中有精确等式
\[
 K(R^{(j)}(0):R\text{ 如上},\,j\ge1)=F_p(Y_p).
\]
上界由[展开](gamma_dwork_jets_zh.md)得到。反向取 \(R(s)=(-p)^s\Gamma(1+s)/\Gamma(1+ps)\)，导数为 \((p-1)Y_p+i\pi\)（选辐角 \(\pi\)）。再取 \(R(s)=r^{(p-1)s}\)，由费马小定理它满足单位条件。

若 \(\gamma\) 在 \(K\) 上代数，则 \(Y_p\) 在 \(F_p\) 上超越，否则 \(X_p=Y_p-\gamma\) 也在 \(F_p\) 上代数，与上节矛盾。因此把 \(\gamma\) 换成任意有理候选值，全部这些导数在 \(K\) 上的多项式关系都相同。这个结论允许同时取任意有限多个阶数，且允许系数用任意多重 ζ 值。它不涉及极限、大小估计或指定局部值的传递。

## 不预设 γ 的性质时

仍采用上节的独立性。令 \(F=K(X_r:r\text{ 为素数})\)。若 \(\gamma\) 在 \(F\) 上超越，则每个 \(Y_p\) 在 \(F_p\) 上超越。若 \(\gamma\) 在 \(F\) 上代数，在 \(F(\gamma)\) 上唯一延拓偏导 \(\partial_p=\partial/\partial X_p\)。有
\[
 Y_p\text{ 在 } F_p \text{ 上代数}
 \quad\Longleftrightarrow\quad \partial_p\gamma=-1.
\]
正向由可分性。反向对 \(Y_p\) 在 \(F\) 上的首一最小多项式求导，系数求导后得到次数更低的消失多项式，故系数全在 \(F_p\)。只有最小多项式中实际出现的有限多个变量可能例外。对任意有限集 \(S\)，这些素数同时例外当且仅当
\[
 \gamma+\sum_{p\in S}X_p
 \quad\text{在}\quad K(X_r:r\notin S)\quad\text{上代数}.
\]
这也说明无法仅凭变量独立把例外数目压到一个。

若允许两个不同素数的全套数据，则第二套提供第一套缺少的 \(X_p\)，两套合成的域恰为 \(F(\gamma)\)。要利用这一点，仍须对同时含 \(Y_p,X_p\) 的关系建立额外的算术约束。
