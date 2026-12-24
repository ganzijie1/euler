# 素数分母的双伽马差值取指数后的代数独立性

沿用[素数幂判据](gamma_schanuel_prime_powers_zh.md)的 \(\mathcal V,K\)，假设 [OpenAI 预印本的 Schanuel 不等式](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)。则下列整个族在 \(K(e)\) 上代数独立
\[
 \exp(\psi(a/p)-\psi(1/p)),\qquad
 p\text{ 为奇素数},\quad 2\le a<p .
\]
这一步不需要假定 \(\gamma\) 有理或无理。

## 有理系数的对数关系

取 \(\zeta_p=\exp(2\pi i/p)\)，令 \(G_{p,a}=\psi(a/p)+\gamma\)。由调和级数的剩余类筛选，
\[
 G_{p,a}=-\log p+\sum_{j=1}^{p-1}
 \zeta_p^{-aj}\log(1-\zeta_p^j).
\]
对数取主支。证明可取 \(H_N-p\sum_{1\le k\le pN,\ k\equiv a\bmod p}1/k\) 的极限，其中零频给出 \(-\log p\)。

若有限个有理数 \(c_{p,a}\) 满足 \(\sum c_{p,a}G_{p,a}\in\mathcal V\)，则对每个 \(p\)，系数 \(c_{p,a}\) 必在 \(a\) 上恒定。为证此点，把式中全部对数连同右端在有理数域上取基。由 Schanuel，这些基向量在代数数域上线性无关。所以可以单独对代数系数施加 Galois 自同构并保持等式。由中国剩余定理，可指定某个 \(p\) 的 \(\zeta_p\mapsto\zeta_p^u\)，固定其他素数的单位根。于是
\[
 \sum_a c_{p,a}G_{p,ua}
\]
与 \(u\in(\mathbb Z/p)^\times\) 无关。对每个非主特征 \(\chi\) 乘 \(\chi(u)\) 求和，得到
\[
 0=\left(\sum_a c_{p,a}\chi(a)^{-1}\right)
 \left(\sum_b\chi(b)G_{p,b}\right).
\]
后一个因子由剩余类展开为 \(-pL(1,\chi)\ne0\)，用到 [Dirichlet 非消失定理与双伽马值的关系](https://mast.queensu.ca/~murty/Okada-space.pdf#page=2)。故仅剩常数特征。反向由 \(\sum_a G_{p,a}=-p\log p\) 得到。

## 指数的超越次数

任意 \(r\) 个不同差值在模去 \(\mathcal V\) 后有理线性无关，因为每个分母块的系数和为零。加入 1 后仍独立，否则 1 属于对数的代数线性包，与 Schanuel 给出的代数独立性矛盾。选取包含所需对数的有限维子空间，取基长 \(h\)。对基、1 及这 \(r\) 个差值使用 Schanuel，所得超越次数至少 \(h+1+r\)。差值已属于基与代数数生成的域，所以 \(e\) 与这 \(r\) 个指数必须全部代数独立。允许基包含任意额外有限个对数即得结论。

## 剩余的一个量

若令 \(U_{p,a}=\exp\psi(a/p)\)，则 \(\prod_a U_{p,a}=p^{-p}\exp(-(p-1)\gamma)\)。在根式扩张内，全部 \(U_{p,a}\) 可由这些独立的比值以及同一个量 \(\exp(-\gamma)\) 恢复。若 \(\gamma\) 有理，后者在 \(K(e)\) 上代数，这与上述比值的独立性完全相容。
