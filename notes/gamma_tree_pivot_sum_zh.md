# 树函数末系数的平均增长率

令 \(d_m\) 如[末系数笔记](gamma_tree_pivots_zh.md)，取 \(d_1=1\)，素数下标跳过。则
\[
 \sum_{\substack{m\le N\\ m\ {\rm 合数}}}\log d_m\sim N^2/2.
\]
因此平均而言，对数代价与 \(m\) 相当，而[误差衰减](gamma_tree_radius_zh.md)的对应系数为 \(\log|\rho|=2.088\ldots\)。这个平均估计尚不足以同时控制一个向量的全部坐标。

## 指数表示

令 \(x_m=((L_{m,q})_{q\le N},R_m)\) 为[部分和](gamma_tree_siegel_zh.md)的素数对数系数和有理部分，另加有理坐标的单位向量 \(e\)。令 \(M\) 由全部这些向量整生成，\(M_0\) 只用 \(e\) 与素数下标行。则
\[
 [M:M_0]=\prod_{m\le N,\ m\ {\rm 合数}}d_m .
\]
依次加入合数行，尚未到达的较大素数行无法参与关系，因为其最大素数坐标单独非零。每次扩张的指数便是相应的 \(d_m\)。又
\[
 \log\operatorname{covol}(M_0)=\sum_{q\le N}\log(q^q/q!)=o(N^2)
\]
（此处及下文 \(q\) 限于素数）。注意 \(M\) 的第 \(q\) 个对数坐标位于 \((q^q/N!)\mathbb Z\)，因为每个涉及的 \(j\) 均有 \(q\mid j,\ m\ge j\ge q\)。有理坐标的分母整除 \(N!\operatorname{lcm}(1,\ldots,N)\)。故总对数指数至多 \(\sum_{q\le N}\log(N!/q!)+O(N\log N)=(1/2+o(1))N^2\)。

## 选取大素数坐标

固定 \(K\ge2\)。投影到 \(N/K<q\le N\) 的素数对数坐标，记投影为 \(\Pi\)，坐标个数为 \(b\)。有
\([M:M_0]\ge[\Pi M:\Pi M_0]\)，且 \(\Pi M_0\) 的余体积对数仍为 \(o(N^2)\)。令 \(J\) 为[大素数倍数](gamma_tree_filter_zh.md)集合，\(r=|J|=O_K(N/\log N)\)。每个 \(j\in J\) 只含一个这样的大素数，次数为 1。

用最后 \(2r+1\) 行，在 \(J\) 上得到的系数是
\[
 w_j^{(N)}R_s(1/j),\quad
 R_s(X)=\prod_{t=0}^{s-1}(1-(N-t)X),\quad 0\le s\le2r.
\]
对于每个 \(K<p\le N/K\) 的素数，都有 \(p\nmid j\)。依[模素数次数论证](gamma_tree_volume_zh.md)，\(R_s\) 模 \(p\) 的次数遍历 \(0,\ldots,r-1\)，取相应 \(r\) 行，其系数行列式为单位。因此不带 \(w_j^{(N)}\) 的取值矩阵的行格在 \(\mathbb Z_p^r\) 中的指数赋值为
\[
 v_p(\Delta),\qquad \Delta=\prod_{i<j,\ i,j\in J}(j-i)
\]
（这里说的是所取 \(r\) 行）。乘回权重并将同一个 \(q\) 的倍数相加后，指数损失至多仍为 \(v_p(\Delta)\)。这由满秩子格在投影下的指数不增得到。完整的 \(\mathbb Z_p^r\) 经上述加权投影得到的每个坐标理想至少包含 \(w_q^{(N)}\mathbb Z_p\)。

## 合并各处

对 \(K<p\le N/K\)，\(\Pi M_0\) 的行列式赋值为
\(-\sum_{N/K<q\le N}v_p(q!)\)，故
\[
 v_p([\Pi M:\Pi M_0])\ge
 \sum_{N/K<q\le N} v_p((N-q)!)-v_p(\Delta).
\]
将上式乘 \(\log p\) 求和，损失 \(\log|\Delta|\le r^2\log N=o_K(N^2)\)。每个 \((N-q)!\) 中被略去的 \(p\le K\) 和 \(p>N/K\) 部分的总对数为 \(O_K(N)\)，因此得到下界
\[
 \sum_{N/K<q\le N}\log((N-q)!)-o_K(N^2)
 =\tfrac12(1-1/K)^2N^2+o_K(N^2).
\]
这里用 \(\log(u!)=u\log N+O(N)\) 对 \(0\le u\le N\) 一致成立。先令 \(N\) 趋于无穷再令 \(K\) 趋于无穷，得到结论。
