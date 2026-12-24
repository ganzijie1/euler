# 消去指定大素数倍数时整数权重格的余体积

取[显式权重笔记](gamma_tree_filter_zh.md)的 \(J,r,K\)，固定 \(K\ge2\)。取 \(L=r+d,\ 0\le d\le Cr\)，令 \(\Lambda\subset\mathbb Z^{L+1}\) 为满足
\[
 \sum_{s=0}^L a_s w_j^{(N-s)}=0\qquad(j\in J)
\]
的格。则秩为 \(d+1\)，且在自身实张成空间内
\[
 \log\operatorname{covol}(\Lambda)
 \ge r(d+1)\log N+\tfrac12 r^2\log(N/r)-O_{C,K}(r^2).
\]
当 \(K=2\)，这些约束恰为消去 \(N/2<p\le N\) 的所有对数。更大 \(K\) 时是充分条件。

## 多项式坐标

令 \(R_s(X)=\prod_{t<s}(1-(N-t)X)\)，\(J_0(X)=\prod_{j\in J}(1-jX)\)。条件等价于
\[
 \sum_s a_s R_s(X)=J_0(X)Q(X),\qquad \deg Q\le d.
\]
因左侧各基次数递增，得到秩结论。\(Q\) 为整系数，由 \(J_0(0)=1\) 可递推看出。记 \(I\) 为所有可行 \(Q\) 在整数系数格的指数。

由 \(X=Y/N\) 换元，得到
\[
 \log\operatorname{covol}(\Lambda)=\log I-\tfrac12d(d+1)\log N+O_C(r^2).
\]
具体地，基 \(R_s(Y/N)\) 与单项式基的双向转换算子范数均至多 \(e^{O(L)}\)。正向直接展开，反向用 \(Y R_s(Y/N)=N(R_s-R_{s+1})/(N-s)\)。乘以 \(J_0(Y/N)\) 及其截断逆也至多耗费 \(e^{O(L)}\)，后者用完全齐次对称多项式的项数界。故除坐标缩放外，体积的对数误差为 \(O(L(d+1))\)。

## 指数的下界

在可行的 \(Q\) 中按次数递增取三角格基。次数 \(u\) 的首项系数乘以 \(\prod_{j\in J}j\) 必为 \((N)_{r+u}\) 的倍数，比较等式两边最高次即可。于是 \(p\le L\) 对 \(\log I\) 的贡献至少为
\[
 (r(d+1)+d(d+1)/2)\log L-O_{C,K}(r^2).
\]
这里每个 \(j\in J\) 的小素数部分至多为 \(K\)，区间阶乘的小素数估计沿用[筛界和赋值求和](gamma_tree_filter_zh.md)。

对 \(L<p\le N/K\)，若 \(p\mid N-t,\ 0\le t<L\)，在 \(X=1/(N-t)\) 处代入。右边 \(J_0\) 赋值为 \(-r\)，左边只有 \(s\le t\) 可贡献，赋值至少为 \(-t\)。故
\[
 (N-t)^dQ(1/(N-t))\equiv 0\pmod{p^{L-t}}.
\]
这是系数向量上的一个本原同余，因为最高次系数乘以 1。不同 \(t\) 所用素数两两不交。故这一段对 \(\log I\) 的贡献至少为 \(\tfrac12 L^2\log(N/L)-O_{C,K}(L^2)\)，具体求和同前文。合并两段，再减去坐标缩放的对数，即得结论。

若要在此格中找到 \(d+1\) 个相互独立的向量，各自最大坐标至多 \(H\)，则
\[
 (d+1)\log(H\sqrt{L+1})\ge\log\operatorname{covol}(\Lambda).
\]
这个下界约束张成全空间的代价。它仍允许存在两个较小而输出独立的向量。

## 窗口宽度与约束数成比例时的主项

若另有 \(d\ge c r\)，其中 \(c>0\) 固定，则
\[
 \log\operatorname{covol}(\Lambda)
 =\left(\tfrac12 r^2+rd\right)\log N+O_{c,C,K}(r^2).
\]
令 \(\mathcal R\) 为 \(R_0,\ldots,R_L\) 张成的整数格，\(\mathcal P=\mathbb Z[X]_{\le L}\)。由三角性得
\[
 I=[\mathcal R+J_0\mathbb Z[X]_{\le d}:\mathcal R]
 =\frac{\prod_{s\le L}(N)_s}
 {[\mathcal P:\mathcal R+J_0\mathbb Z[X]_{\le d}]} .
\]
分母的对数至多 \(O_{c,C,K}(r^2)\)。事实上对 \(p>\max(K,2L/d)\)，模 \(p\) 的 \(R_s\) 次数为 \(s\) 减去前 \(s\) 个因子中被 \(p\) 整除的参数个数。故这些次数从 0 逐次增加 0 或 1，达到至少 \(r-1\)。可取出一组张成全部次数低于 \(r\) 的多项式。若 \(p\nmid\prod_{i\in J}i\)，则 \(J_0\) 模 \(p\) 仍有次数 \(r\)，所以两部分合在一起模 \(p\) 满秩。唯一可能剩下的素数是有界素数和 \(p>N/K\)。有界素数在分子中总贡献为 \(O_{c,C,K}(r^2)\)，而后者由长度 \(L\) 的区间筛界也只贡献 \(O_{C,K}(r^2)\)。代回坐标缩放公式即得主项。
