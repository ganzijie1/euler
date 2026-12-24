# 整数输出的最小二次代价与对数渐近式

沿用[加权代价](gamma_tree_projection_zh.md)的记号，在支集 \([1,X]\) 中取给定整数输出 \(A,B\) 且对数和为零的整数权重。则
\[
 \lim_{X\to\infty}(\log X)\min_w\sum_{j\le X}\frac{w_j^2}{j^3}
 =144(B-A\gamma)^2.
\]
即使去掉 \(j<(\log X)^4\) 的所有坐标，公式仍成立。

由 Cauchy 不等式及 \(\sum_{j\le X}j^3 R_j^2=(\log X)/144+O(1)\) 得下界。以下将代价的平方根记为 \(E\)。

置 \(T=\lceil\log X\rceil,\ M=T^4,\ Y=M^2,\ Z=\lfloor X/(16MT^2)\rfloor\)。取 \(v=A(2e_M-e_{M^2})\)。对 \(Y\le j\le Z\) 令
\[
 z_j=e_j-2e_{Tj}+e_{T^2j},\quad
 S=\sum_{Y\le j\le Z}1/j=\log X+O(\log\log X),\quad
 c=\frac{B-h(v)}{\sum_{Y\le j\le Z} j h(z_j)}.
\]
分母为 \(-(1+O(T^{-2}))S/12\)。用最近整数 \(b_j\) 代替 \(cj\)，则
\[
 \delta=B-h(v+\sum b_j z_j)=O(Y^{-1}),\qquad
 E(\sum b_j z_j)\le(1+T^{-3/2})^2(|c|\sqrt S+O(Y^{-1})).
\]
第一式用 \(\sum_{j\ge Y}j^{-2}\ll1/Y\)，第二式将三个伸缩分别取范数，再用三角不等式。

对 \(\delta\) 使用前文的二叉树，根为 \(M\)，末层长度取不小于 \(T^2 Z\) 的最小二次幂。最大坐标小于 \(4(M+1)T^2 Z\le X\)，分母所需素数幂均被覆盖。由于 \(\delta=O(M^{-2})\)，根及各节点仍有 \(|u_j|\ll j\)。每个坐标只出现在至多四个 \(V_j\) 中，故
\[
 E(\sum u_j V_j)^2\ll\sum_{\ell=0}^{O(\log X)}\frac{2^\ell}{2^\ell M}
 \ll T^{-3}.
\]
又 \(E(v)\ll |A|M^{-3/2}\)，合并即得上界。

特别地，即使固定 \((A,B)=(0,1),(1,0)\)，两组代价也同时趋于零。以二次代价趋零作为判据时，必须额外乘上 \(\log X\) 才能控制实误差。

## 两组独立输出

令 \(F(X)\) 为两组行列式等于 1 的整数输出所需的最小较大二次代价，即最小化 \(\max_i E(w_i)^2\)。则
\[
 \lim_{X\to\infty}(\log X)F(X)=
 \begin{cases}
 144/q^2 & \gamma=p/q,\ (p,q)=1,\\
 0 & \gamma\notin\mathbb Q.
 \end{cases}
\]
有理时，至少一组满足 \(|qB-pA|\ge1\)，由一致的 Cauchy 下界得到下极限。取第一组 \((q,p)\)，第二组用 Bézout 等式，固定后用主定理给出上极限。无理时，先固定任意一对相邻收敛分数，按行列式的符号排序，再让 \(X\) 趋于无穷。最后令收敛分数阶数增大。
