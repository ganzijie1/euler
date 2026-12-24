# Schanuel 对数独立性给出的斜率关系判据

沿用[迭代伸缩](gamma_quantum_iterate_zh.md)的正实参数 \(c_i\)，允许它们为正代数数。设 \(h_i>1\)，给出实端斜率
\[
 b_i=-2\gamma+2\log c_i/(h_i-1).
\]
记 \(\beta_i=c_i^{1/(h_i-1)}\) 为正实根。下面以 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 所述结论为前提。只用其中的代数数对数情形。若正代数数 \(\alpha_j\) 乘法独立，则其对数在 \(\overline{\mathbb Q}\) 上代数独立。

## 何时能分离常数

在 \(\beta_i\) 生成群的有理幂闭包中取一组乘法基 \(\alpha_j\)，写 \(\log\beta_i=\sum_j M_{ij}\log\alpha_j\)。记 \({\bf1}\) 为全 1 列，\(U=\operatorname{im}M\) 定义于有理数域。

若 \({\bf1}\notin U\)，取 \(w^t M=0,\ w^t{\bf1}=1\)，则 \(w^tb=-2\gamma\)。这样的权重可以选为有理数。此结论不依赖 Schanuel。

若 \({\bf1}\in U\)，在假设 \(\gamma\) 代数时，\(b\) 在代数数域上的全部多项式关系恰为 \(U\) 的线性方程生成的理想。事实上 \(b=2M(\log\alpha-\gamma v)\)，其中 \(Mv={\bf1}\)，所以括号内各坐标仍代数独立。任何有理函数在此点取代数值，只要系数代数且分母非零，就在 \(U\) 上恒等于此值。替换 \(\gamma\) 为任意代数数，所有这些关系完全相同。

特别地，若全部伸缩都在同一个固定素数 \(p\) 及同一个延拓赋值处临界，则 \(v_p(\beta_i)=-1/(p-1)\)。因此 \(v_j=-(p-1)v_p(\alpha_j)\) 给出 \(Mv={\bf1}\)。即使允许任意多项式，在 \(\gamma\) 代数的假设下，同一处临界斜率的这些关系仍无法区分不同代数候选。

## 两个素数的三个伸缩

取 \(p\ne q\) 为奇素数。选三组 \((h_i,c_i)\)
\[
 (p,1/p),\quad (q,1/q),\quad (q,p^{q-1}/q).
\]
各自通过[局部匹配](gamma_quantum_scale_matching_zh.md)的次数和剩余类检验，第三组用 Fermat 小定理。直接得到
\[
 b_3-b_2=2\log p,\qquad
 b_1+\frac{b_3-b_2}{p-1}=-2\gamma .
\]
三个局部斜率分别是
\[
 a_p,\qquad a_q,\qquad a_q+2\log_q p .
\]
这里后两项的差在 \(\mathbb Q_q\)，第一项在 \(\mathbb Q_p\)。实端抵消没有提供把该差送往 \(\mathbb Q_p\) 的映射。若把对数作为有标记的 Kummer 周期，在 \(p\) 处用 \(\log_p p=0\) 后只剩下 \(a_p\)。尚需证明实端有理关系会保持这一局部标记。
