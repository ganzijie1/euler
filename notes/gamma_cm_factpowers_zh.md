# 双积分指数值的两种情形

记 \(X_p=\log p,\ Y_p=\gamma X_p,\ E_p=\exp Y_p\)，其中 \(Y_p\) 可由[有理参数的正双积分](gamma_cm_factpositive_zh.md)给出。设 \(K=\overline{\mathbb Q}(\gamma,X_p:p\text{ 素})\)。以下独立性使用 [Schanuel 命题](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)。

* 若 \(\gamma\) 有理，全部 \(E_p\) 代数。
* 若 \(\gamma\) 无理，集合 \(\{e^\gamma\}\cup\{E_p:p\text{ 素}\}\) 在 \(K\) 上删去至多一项就代数独立。若 \(\gamma\) 代数无理，则无需删项。

证明固定 \(n\) 个素数。对数 \(X_i\) 代数独立。考虑 \(2n+1\) 个数
\[
 X_1,\ldots,X_n,\quad\gamma,\quad \gamma X_1,\ldots,\gamma X_n.
\]
若 \(\gamma\) 无理，至多有一条独立有理线性关系。事实上任何关系都给出 \(\gamma=B(X)/A(X)\)，其中 \(B\) 为非零有理齐次一次式，\(A\) 为非零仿射一次或常数多项式。两者互素，否则 \(\gamma\) 有理。由 \(X\) 的代数独立性和唯一分解，另一表示必与之成比例。

当没有线性关系时，Schanuel 命题给出原数和指数合起来的超越次数至少为 \(2n+1\)。扣去原数至多 \(n+1\) 个自由度，留下至少 \(n\)。若有一条线性关系，合计至少为 \(2n\)，原数仅有 \(n\) 个自由度，仍留下至少 \(n\)。若 \(\gamma\) 代数无理，则没有线性关系，原数仅有 \(n\) 个自由度，留下 \(n+1\)。

对任意有限子集，额外加入任意有限多个素数及其对数，再去掉新加入的指数值，亏损上界仍为一。故在全域 \(K\) 上亦成立。若有最小有限相关集，删除其中任一项后，该项在其余项上代数，另一条不包含该项的相关性会使某有限集亏损至少二。此即结论。

这里得到的是条件分支。尚未证明任一 \(E_p\) 超越，也未排除全部 \(E_p\) 代数。
