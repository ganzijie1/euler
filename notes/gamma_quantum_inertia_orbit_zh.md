# 普通周期上方的伸缩斜率与惯性轨道

以下以 [OpenAI 预印本 Monodromy and algebraic relations among periods](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex) 中的周期轨道定理为前提。该文导言第 177 至 195 行给出了所用形式。对符合原文假设的系统，在逆比较矩阵处成立的代数数系数多项式关系，在二进 Galois 像的 Zariski 闭包单位分支作用下仍成立。

取有限个奇素数组成的集合 \(S\)。令 \(F_S\subset\mathbb C\) 为代数数和以下比较矩阵元生成域在复数中的相对代数闭包。所取系统满足上述定理的假设，且其二进实现在 \(S\) 中各素数上方所有位置的惯性像有限。记没有额外条件时的域为 \(F_\emptyset\)。每个元素只涉及有限项，可统一到一个数域和一个直和系统。

## 对数的惯性轨道

有
\[
 \operatorname{trdeg}_{F_S}F_S(\log p:p\in S)=|S|.
\]
将有限多个背景系统与每个 \(p\in S\) 的 Kummer 相对上同调
\(H^1(\mathbb G_m,\{1,p\})\)
取直和。Betti 路径选正实线段和绕原点的圆，积分给出 \(\log p,2\pi i\)。在 \(p\) 上方的惯性群上，二次幂单位根不动，各 \(q\ne p\) 的相容二次幂根也不动，因为它们是局部单位且剩余特征为奇数。对 \(p\) 本身，取 \(2^n\) 次根在最大非分歧扩张上有无界分歧度，由赋值 \(v(p)/2^n\) 的分母可知。故二进 Kummer 余循环的惯性像无限。再限制到固定背景系统的开子群，像仍无限。

因此 Zariski 闭包单位分支包含单独平移这条路径的整个加法群。可以先在二进域上验证，因为路径和圆给出的幺幂方向定义在有理数上，而轨道定理保证群下降。换成积分矩阵，相应作用将 \(\log p\) 改成 \(\log p+\lambda\,2\pi i\)，符号取决于逆矩阵约定，\(\lambda\) 遍历复数。所有背景坐标固定，其他对数固定。对各 \(p\) 合并，得到全平移空间。清分母再应用周期轨道定理，即得对数在背景域上代数独立，系数域作代数扩张不影响超越次数。

## 欧拉常数的伸缩斜率

取 \(b_p=-2\gamma-2\log p/(p-1)\)。则存在一个固定有限奇素数集 \(E\)，使对所有与 \(E\) 不交的有限 \(S\)，
\[
 \operatorname{trdeg}_{F_S(\gamma)} F_S(\gamma,b_p:p\in S)=|S|.
\]
若 \(\gamma\notin F_\emptyset\)，则它在包含所有这些对数的 \(F_\emptyset\) 上超越，可取 \(E=\emptyset\)。若 \(\gamma\in F_\emptyset\)，其代数关系只用到有限个系统。将它们的有限多个坏素数纳入 \(E\)，则 \(\gamma\in F_S\)，应用上节。这里所用系统在有限多处之外无分歧，来自代数簇及配对的铺开与基变换。

特别地，若 \(\gamma\) 是代数数，总可取 \(E=\emptyset\)。故只要对一个奇素数 \(p\) 能证明 \(b_p\in F_{\{p\}}\)，就能推出 \(\gamma\) 超越。目前还没有这样的表示。这个结论允许背景系统随 \(p\) 变化，并且只在普通周期部分使用了轨道定理。
