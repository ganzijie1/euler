# 同一对尺度得到的两组常数

固定素数 \(p\ge5\)，取 \(q=p^h\)。记 \(G_p\) 为[中心展开](gamma_toeplitz_local_zh.md)的函数，\(g\) 为[倒数尺度](gamma_toeplitz_reciprocal_zh.md)中的 Gamma 对数差。定义
\[
 A_\infty(q)=-\log2+\frac2q\sum_{j=1}^{q-1}g(j/(2q)),\qquad
 A_p(q)=-\log_p2+\frac4q\sum_{j=1}^{q-1}G_p(j/(2q)).
\]
因 \(G_p(1-x)=-G_p(x)\)，上式使用同一组系数。则
\[
 \lim_{h\to\infty}\frac{p A_v(pq)-A_v(q)}{p-1}
 =\begin{cases}
  1+4\eta'(-1),&v=\infty,\\
  \gamma_p,&v=p .
 \end{cases}
\]
第一行由 \(A_\infty(q)=\beta_{1/q}+\log q-q^{-1}\log\pi\) 及[实端零点公式](gamma_toeplitz_dual_zh.md)得到。

## 局部证明

令 \(Q=pq\)，\(f(x)=x(\log_p(x/2)-1)\)，用 \(I\) 表示单位部分的 Volkenborn 积分，即
\(I(F)=\lim_{s\to\infty}p^{-s}\sum_{1\le a<p^s,\ p\nmid a}F(a)\)。
设 \(R(Q)=Q^2(A_p(Q)+\log_p2)\)。从 \(R(Q)\) 减掉 \(pR(q)\) 只留单位下标，得
\[
 R(Q)-pR(q)=2\sum_{\substack{1\le a<Q\\p\nmid a}}\int_{\mathbb Z_p}f(a+2Qt)\,dt
\]
其中右侧也是 Volkenborn 积分。写 \(D=d/dx,\ \mathcal B(z)=z/(e^z-1)\)。在每个单位圆盘上用 Taylor 级数，对 \(a+2Qt\) 的平均算子为 \(\mathcal B(2QD)\)，对 \(a+Qt\) 的平均算子为 \(\mathcal B(QD)\)。利用
\(\mathcal B(2z)=\mathcal B(z)2/(1+e^z)\)，再将所有单位剩余类合并，得到
\[
 R(Q)-pR(q)=2Q I\left(\frac{2}{1+e^{QD}} f\right).
\]
这里算子公式按幂级数解释。对 \(p\ge5\) 和 \(v_p(Q)\ge2\)，Taylor 级数的指数衰减抵消了 Bernoulli 数和求导系数的分母。具体地，单位圆盘上 \(f^{(m)}/m!\) 在 \(m\ge2\) 时为 \((-1)^m x^{1-m}/(m(m-1))\)。对 \(I(x^{1-m})\) 按模 \(p\) 展开，二项式系数整且第 \(j\) 项含 \(p^jB_j\)，所以赋值至少为 \(-1\)。这也保证这里的逐项积分可行。

\(I(f)=0\)，因为 \(f\) 为奇函数，按单位剩余类取负后积分不变。后者也可由平移差商推出，将 \(f\) 在非单位处延为零后，其在零处的导数为零。代入 \(2/(1+e^z)=1-z/2+O(z^3)\)，得
\[
 R(Q)-pR(q)=-Q^2 I(\log_p(x/2))+O_p(Q^4).
\]
由[局部常数定义](gamma_dwork_diamond_zh.md)，有 \(I(\log_p(x/2))=-(1-1/p)(\gamma_p+\log_p2)\)。再由 \(Q=pq\) 得结论。

## 两个尺度的有限层秩

在[全部奇特征计算](gamma_toeplitz_weight_zh.md)中，\(q=p^h\) 的正向权重为 \(W_q(v)\)。倒数尺度的权重为
\[
 q^{-2}\big(2W_q(v/2)-W_q(v)\big).
\]
按 \(\sum_v\chi(v)\) 取 Fourier 系数，在本原奇特征处，两列系数的比例为 \((2\chi(2)-1)/q^2\)。取单位群的忠实特征及其共轭。两者均为本原奇特征，且 \(p\ge5\) 时 \(2\) 的阶大于 2，故两个比例不同。这说明两列在本原部分上线性无关。用最大导子消元，所有 \(p\ge5,h\ge1\) 的这两组列联合线性无关。

因此，在 [Long 与 Le Blanc 定理 9.2](https://hexagonmath.org/pdf/2612.01535v1#page=25) 的假设下，\(\beta_q,A_\infty(q)\) 的所有有限子集在 \(\operatorname{ecl}(\varnothing)\) 上指数代数独立。即使假定 \(\gamma\) 是有理数，有限层的独立性本身也不会给出极限的有理关系。

## 全部高阶系数

令 \(\tanh(z/2)=\sum_{j\ge0} d_j z^{2j+1}\)。对 \(j\ge1\) 定义
\[
 Z_\infty(2j+1)=\zeta(2j+1),\qquad
 Z_p(2j+1)=\frac{p}{p-1}\frac{I(x^{-2j})}{2j}.
\]
实端在 \(z\downarrow0\) 时的渐近展开为
\[
 \beta_{1/z}\sim\gamma+\sum_{j\ge1}2d_j(2j)!\, Z_\infty(2j+1)z^{2j}.
\]
这是把阈值积分逐阶展开，固定阶余项可由相应的下一个幂和有限的指数矩控制。在局部端对 \(Q=pq\) 有收敛等式
\[
 \frac{pA_p(Q)-A_p(q)}{p-1}
 =\gamma_p+\sum_{j\ge1}2d_j(2j)!\, Z_p(2j+1)Q^{2j}.
\]
由 \(2/(1+e^z)=1-\tanh(z/2)\) 和 \(f^{(2j+1)}(x)=-(2j-1)!x^{-2j}\) 直接得到。因而两端全部高次项使用相同的有理系数。逐项对应仍需要额外的理由才能把实端常数项的有理性传递给局部端。
