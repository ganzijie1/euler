# 连续下标上的一次张量

采用[移动张量](gamma_bessel_moving_zh.md)的 E 函数估计。固定 \(0<\alpha<1,\ \lambda>1\)，令 \(\epsilon_j\to0\)。考虑所有下标 \(n\le j\le\lambda n\) 上满足
\[
 v\in\mathbb Z^5,\quad 0<\|v\|\le D_j^\alpha,\quad
 \|F_jv\|\le D_j^{\epsilon_j}
\]
的向量。若 \(2\le r\le5\) 且 \(6\lambda\alpha<r\)，则充分大时这些向量共同张成的空间维数小于 \(r\)。

证明中记 \(L(v)=(1,-t,-z,-w,z^2+tw)v\)。按[增长分类](gamma_bessel_growth_zh.md)的换基，每个向量在固定基 \(P_0\) 中的首坐标 \(L(v)\) 至多 \(D_n^{-1+o(1)}\)，中间三坐标至多 \(D_n^{o(1)}\)，末坐标 \(v_5\) 至多 \(D_n^{\lambda\alpha+o(1)}\)。这里用到 \(\log D_{\lfloor\lambda n\rfloor}/\log D_n\to\lambda\)。

若有 \(r\) 个独立向量，取整数 \(B=\lceil D_n^{\lambda\alpha/r}\rceil\)。将它们以 \(0,\ldots,B\) 作系数线性组合，把所得末坐标排序，取相邻差中最小的一个。这样得到非零整数向量 \(v_*\)，其末坐标绝对值至多
\[
 2rB D_n^{\lambda\alpha+o(1)}/((B+1)^r-1)
 \le D_n^{\lambda\alpha/r+o(1)}.
\]
因此 \(\|v_*\|\le D_n^{\lambda\alpha/r+o(1)}\)，而 \(|L(v_*)|\le D_n^{-1+\lambda\alpha/r+o(1)}\)。与一次张量下界 \(|L(v_*)|\gg_\delta \|v_*\|^{-5-\delta}\) 比较即得矛盾。

若 \(\alpha<1/3\)，取 \(1<\lambda<1/(3\alpha)\) 可使上述秩至多一。如果每个充分大下标都有这样的非零向量，相邻两项迫使所有向量在同一条有理直线上。其本原整数生成元在 \(L\) 下取固定非零值，不能趋于零。因此有无穷多个下标不存在这种向量。
## 四个独立向量的限制

若 \(\beta=\lambda\alpha<3/4\)，则维数至多为三。假设有四个独立向量，取其四阶带符号子式向量 \(Y\)。记 \(D=D_n\)。在换基后的坐标中，删去首行的子式至多为 \(D^{\beta+o(1)}\)，其余子式至多为 \(D^{\beta-1+o(1)}\)，因为含首行且最多含一次末行。还原坐标即有
\[
 Y=q(1,-t,-z,-w,z^2+tw)^{\mathsf T}+O(D^{\beta-1+o(1)}),
 \qquad q=Y_1\in\mathbb Z,\quad |q|\le D^{\beta+o(1)}.
\]
因 \(Y\) 是非零整数向量，\(q\ne0\)。取 \(p=-Y_3\)，则 \(p=q/I+O(D^{\beta-1+o(1)})\)，所以 \(p\ne0\) 且
\[
 \max(\|pI\|,\|pJ\|,\|2pH\|)\ll D^{\beta-1+o(1)}.
\]
另一方面这三个距离的最大值至少为 \(c_\delta |p|^{-1/3-\delta}\)。事实上若相应最近整数为 \(a,b,c\)，用抽屉原理取非零整数三元组 \(h\) 高度 \(O(|p|^{1/3})\) 使 \(h\cdot(a,b,c)\equiv0\bmod p\)。对 \(h\cdot(I,J,2H)-h\cdot(a,b,c)/p\) 使用前述预印本的三函数下界，得到所需结论。比较指数要求 \(1-\beta\le\beta/3\)，矛盾。

若 \(\beta<1\)，五个独立向量的行列式同理至多为 \(D^{\beta-1+o(1)}\)，与其为非零整数矛盾。

