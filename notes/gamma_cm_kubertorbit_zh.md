# 整数逼近的全部原始奇特征方向

对[整数权重](gamma_cm_kubertinteger_zh.md)的 \(Z_n\)，取 \(G=(\mathbb Z/Q)^\times\) 上的函数
\[
 f(u)=-\sum_{j=0}^{n-1}c_j\{u(4j+1)^2/Q\}.
\]
所有平移 \(f(vu)\) 在常数函数模掉后所张成的空间，维数至少为
\[
 \frac{Q}{2}\prod_{p\mid Q}(1-1/p)^2.
\]
此结论仅涉及有理数矩阵。

事实上 \(j>0\) 时 \(4j+1\mid L\)，其项来自严格小于 \(Q\) 的约数。每个模 \(Q\) 的原始奇特征 \(\chi\) 均与这些项正交。故
\[
 \sum_{u\in G}f(u)\overline{\chi(u)}=c_0 L(0,\bar\chi)\ne0 .
\]
这里使用 [Dirichlet 函数方程](https://dlmf.nist.gov/25.15)和[非主特征在 1 的非零性](https://math.mit.edu/classes/18.785/2021fa/LectureNotes19.pdf#page=12)。每个这样的特征由平移后按特征取平均得到。对每个 \(p^e\Vert Q\) 有 \(e\ge5\)，局部原始特征数为 \(\varphi(p^e)-\varphi(p^{e-1})\)。模 \(2^e\) 部分乘以模 4 的奇特征保持原始性并互换奇偶性，因此全体中恰有一半为奇。这给出维数下界。即使用 \(\prod_{i=2}^{4n}(1-1/i)=1/(4n)\) 也得到至少 \(Q/(32n^2)\) 个方向。

在[相对 Schanuel 预印本定理 9.2 的假设](https://hexagonmath.org/pdf/2612.01535v1#page=25)下，这还是将所有参数按单位平移所得 Gamma 单项式族的指数超越次数下界。移位到 \(1+\{ux\}\) 引入的有理因子不影响结论。

[OpenAI 原文的 jet filtration 段](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)在固定阶数与次数下控制子式，并使用固定数域。若在同一线性空间内同时容纳上述所有平移，维数随 \(n\) 至少指数增长。这里没有排除对单个值的其他表示，也没有断言比较估计在可变维数下一定失效。
