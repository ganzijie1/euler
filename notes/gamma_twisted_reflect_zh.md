# 让平移量与幂次同时变化时的唯一例外

沿用[正幂偶阶导数](gamma_twisted_powers_zh.md)的代数独立性前提。对任意代数数 q 与任意正实代数数 m，考虑
\[
 \mathcal D_{q,m}=\left(
 \left.\frac{d^{2j}}{dz^{2j}}\big(e^{qz}\Gamma(1+z)\big)^m\right|_{z=0}
 \right)_{j\ge1}.
\]
若 \(\gamma\) 超越，所有参数对中至多一对使其组内代数相关。若 \(\gamma\) 代数，恰好 \(q=\gamma\) 的所有幂次给出相关组。

## 反射

在 \(K=\overline{\mathbb Q}\) 上引入变量 \(X,T,Z_2,\ldots,Z_N\)，取值分别为 \(-\gamma,\zeta(2),-\zeta(3)/3,\ldots,-\zeta(2N-1)/(2N-1)\)。将前文的奇对数写为
\[
 J_q=(X+q)z+\sum_{j=2}^N Z_jz^{2j-1}.
\]
第 j 个偶系数 \(E_j\) 来自 \(\exp(mA)\cosh(mJ_q)\)。第一个为
\(m T/2+m^2(X+q)^2/2\)，之后每个 \(E_j\) 对 \(Z_j\) 线性，系数为 \(m^2(X+q)\)，其余只包含较早变量。因此
\[
 K[X,T,Z_2,\ldots,Z_N,(X+q)^{-1}]
 =K[X,E_1,\ldots,E_N,(X+q)^{-1}]
\]
且右侧在局部化前的变量代数独立。

假定 \(\gamma\) 超越。若某组有关系，取 N 大到足以包含该关系。取值核为高度 1 素理想，记生成元为 P。取该组的不可约关系 Q。它在右侧环仍然不可约，代入后属于局部化的取值核，因为 \(X+q\) 取值非零。因此
\[
 Q(E_1,\ldots,E_N)=c(X+q)^b P,\qquad c\in K^\times,\quad b\in\mathbb Z .
\]
对合 \(X\mapsto-X-2q,\ Z_j\mapsto-Z_j,\ T\mapsto T\) 固定各 \(E_j\)，故将 P 送到 \((-1)^bP\)。若另一个平移量也出现关系，可先取共同的 N，再合成两个对合。某个非零平移的平方将完全固定 P，且仅改变 X。特征零下这说明 P 与 X 无关，违反 T 与所有 \(Z_j\) 的代数独立性。由[同一平移量的结论](gamma_twisted_powers_zh.md)，幂次也唯一。

若 \(\gamma\) 代数，\(q\ne\gamma\) 时直接使用三角变换及 T 与所有 \(Z_j\) 的代数独立性即可。\(q=\gamma\) 时见前文。

## 有理候选

若在 \(q\in\mathbb Q,\ m\in\mathbb Z_{>0}\) 的全部组中出现两个不同的组内相关例子，则 \(\gamma\) 有理，且两个 q 均等于 \(\gamma\)。反之 \(\gamma\) 有理时会出现无穷多个相关组。这一分类仍允许全部相关组共用一个有理平移量。
