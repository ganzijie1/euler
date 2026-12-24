# 从 Schanuel 超越次数不等式得到的素数幂判据

本页以 [OpenAI 预印本的 Schanuel 不等式](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 为前提。令 \(K\) 为所有代数数与非零代数数的全部复对数生成的域。对任意实数 \(x\) 及不同素数 \(p_1,\ldots,p_n\)，有如下二择一。
\[
 \begin{aligned}
 x\in\mathbb Q&\implies p_j^x\in\overline{\mathbb Q},\\
 x\notin\mathbb Q&\implies
 \operatorname{trdeg}_{K(x)}K(x,p_1^x,\ldots,p_n^x)\ge n-1.
 \end{aligned}
\]
取 \(x=\gamma\)，若能独立证明其中两个素数幂之一为超越数，即可推出无理性。反过来，无理性会保证任意两个不同素数中至少一个幂在 \(K(\gamma)\) 上超越。

## 证明

记 \(\mathcal V=\{z:\exp z\in\overline{\mathbb Q}^{\,*}\}\)，它是有理向量空间。由 Schanuel 不等式，每个有限有理线性无关子集代数独立。置 \(W=\sum_j\mathbb Q\log p_j\)，其维数为 \(n\)。若 \(x\) 无理，则
\[
 r=\dim_{\mathbb Q}(xW\cap\mathcal V)\le1 .
\]
否则存在独立 \(a,b\in W\) 使 \(xa,xb\in\mathcal V\)。在包含四者的有限维对数空间取有理基，四者均变成基变量的一次齐次式。由代数独立性，\(a(xb)=b(xa)\) 是多项式恒等式。因 \(a,b\) 互素，\(xa\) 必为 \(a\) 的有理倍数，矛盾。

取 \(\mathcal V\) 中有限维空间，包含 \(W,xW\cap\mathcal V\) 及任意预先指定的有限组对数，设其基为 \(\ell_1,\ldots,\ell_h\)。对基和全部 \(x\log p_j\) 应用 Schanuel，其有理秩为 \(h+n-r\)。若 \(r=1\)，则 \(x\) 已属于基生成的域。若 \(r=0\)，加入 \(x\) 至多增加一次超越次数。两种情况留给各 \(p_j^x\) 的超越次数均至少为 \(n-1\)。因任何有限组代数关系只用到有限组对数，结论在 \(K(x)\) 上成立。

## 用双伽马函数写出同一个判据

由 [Gamma 乘法公式的对数导数](https://dlmf.nist.gov/5.5#E9)，
\[
 \sum_{a=1}^{p-1}\psi(a/p)=-(p-1)\gamma-p\log p .
\]
故
\[
 p^\gamma=\exp\left[-\frac{\log p}{p-1}
 \left(\sum_{a=1}^{p-1}\psi(a/p)+p\log p\right)\right].
\]
这个等式恰好留下含 \(\gamma\) 的方向。若只比较同一分母下的双伽马函数差值，\(\gamma\) 会被消掉。上述降维给出了两种可能的秩，尚需能区分两种情形的独立信息。
