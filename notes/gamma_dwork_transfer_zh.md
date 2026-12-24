# 几乎所有素数处的一阶关系传递及其边界

本文的线性结论无须假设 Schanuel 猜想或 \(\gamma\) 的代数性质。固定代数闭包到复数及各局部域完备代数闭包的嵌入。记 \(L\) 为代数数的所有复对数在 \(\overline{\mathbb Q}\) 上的线性张成。用 [Baker 对数线性无关定理](https://www.cambridge.org/core/journals/mathematika/article/abs/linear-forms-in-the-logarithms-of-algebraic-numbers-ii/123780AC339E1DAD5460D936F2C863CE) 及 [非零线性形式的超越性，定理 2.2](https://www.impan.pl/shop/publication/transaction/download/product/82806?download.pdf=#page=5)，有
\[
 L\cap\overline{\mathbb Q}=0.
\]
以下两个映射良定
\[
 w_p(\log z)=v_p(z),\qquad \ell_p(\log z)=\log_p z.
\]
第二个映射对系数使用给定的局部嵌入。事实上取对数的有理线性基，Baker 定理保证扩充系数后仍线性无关。有理关系清分母后指数化得到乘法关系，故两映射均保持它。每个固定 \(l\in L\) 仅在有限个有理素数处可能有 \(w_p(l)\ne0\)。

## 结论

对除有限多个以外的每个 \(p\ge5\)，下列复数的**所有代数系数线性关系**都在相应的局部值上成立。

- 代数常数，取给定嵌入。
- 所有 \(p\) 进单位的代数数的复对数，取 Iwasawa 对数。
- [整数样本导数](gamma_dwork_diamond_zh.md) \(D_\infty(r,p^h)\)，取 \(D_p(r,p^h)\)，允许全部 \(h\ge1\) 及既约参数。

这里例外素数集合与系数、参数及关系的长度无关。

## 证明

任一线性关系借助两个 Gauss 公式化成
\[
 b+d\gamma+l=0,\qquad w_p(l)=d/(p-1).
\]
局部端相应表达式为 \(b+d\gamma_p+\ell_p(l)\)，省略系数嵌入。赋值等式见[有理参数计算](gamma_dwork_rational_zh.md)。

若 \(d=0\)，则 \(b=l=0\)，关系传递成立。若任何一个素数出现 \(d\ne0\) 的关系，就固定其给出的分解 \(\gamma=b_0+l_0\)。该分解由直和性质唯一。因此对所有出现此类关系的素数均须
\[
 w_p(l_0)=-1/(p-1).
\]
其个数有限。若 \(\gamma\) 为代数数，\(l_0=0\)，完全没有例外。

## 为什么加一个对数就改变问题

上述全部生成元的张成空间恰为
\[
 \overline{\mathbb Q}+\ker(w_p|_L)+
 \overline{\mathbb Q}\left(\gamma+\frac{\log p}{p-1}\right).
\]
每个 \(\log z-v_p(z)\log p\) 都是一个代数单位在该局部处的对数。由此得到核的描述，再取任一 \(D_\infty\) 即得最后的生成元。

若再加入 \(\log p\mapsto0\)，便能单独提取 \(\gamma\mapsto\gamma_p\)。此扩充若对无穷多个素数保持所有线性关系，即推出 \(\gamma\) 超越。因为代数非零数在几乎所有素数处是单位，而 \(\gamma_p\in p\mathbb Z_p\)。原结论即使在假设 \(\gamma\) 有理时也成立，无法给出这个扩充。

## 采用 Schanuel 结论时的多项式版本

本节以 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 的结论为前提。它蕴含代数数的任意有理线性无关的有限组对数代数独立。

记 \(K_p\) 为由所有局部单位的复对数在代数数域上生成的域，\(K\) 为全部代数数复对数生成的域。对每个 \(p\)，由赋值可知 \(\log p\) 与单位对数空间有理线性独立，故在 \(K_p\) 上超越，且 \(K=K_p(\log p)\)。

令 \(x_p=\gamma+\log p/(p-1)\)。若 \(\gamma\) 在 \(K\) 上超越，则每个 \(x_p\) 都在 \(K_p\) 上超越。否则取定义 \(\gamma\) 的一个多项式，其中只使用有限多个代数数的对数。排除其底数不是局部单位的有限多个素数后，\(\gamma\) 在 \(K_p\) 上代数，故 \(x_p\) 仍在 \(K_p\) 上超越。

因此除有限多个 \(p\) 外，前述生成元的所有代数系数多项式关系也都传递。具体地，把任意给定关系写成有限组有理线性无关的单位对数以及 \(x_p\) 的多项式，则每个系数都必为零。代入局部值自然仍为零。此论证只在多项式环上操作，避免了在局部端除以零的风险。

尤其在假定 \(\gamma\in\mathbb Q\) 时，此多项式结论对每个 \(p\) 成立，此时给 \(x_p\) 指定任意局部值都能保持关系。因此任何仅依赖以上生成元的多项式关系传递的证明，仍需额外输入来约束 \(\gamma\)。


