# 线性区间投影的双边高度估计

设 \(R\) 充分大，固定下标区间 \([\lfloor R/32\rfloor,36R+6]\)。对整数系数 \(c_n\) 施加
\[
 \sum c_n\log n=0,\qquad\sum c_n/n^j=0\quad(j=1,2,4).
\]
记 \(M_R(s,a)\) 为 \(\sum c_n=140\cdot1125 s,\ \sum c_n H_{n-1}=140a\) 时 \(\sum |c_n|\) 的最小值，\(s,a\in\mathbb Z\)。有
\[
 |s|\log R+R^6|1125s\gamma-a|
 \ll M_R(s,a)\ll |s|\log R+R^6|1125s\gamma-a|+R^5/\log R .
\]

## 下界

对数条件给出 \(140\cdot1125s\log R=-\sum c_n\log(n/R)\)。因 \(\log(n/R)\) 一致有界，得到第一项。调和展开消去对数和三个逆幂矩后，剩下的每个误差为 \(O(R^{-6})\)，得到第二项。

## 改善图上取整

在[连通图](gamma_seven_graph_zh.md)中，非根增长因子 \(q_m\ll R^4\)，且全部增长因子的乘积至多 \(L_{36R+6}^7\)，对数为 \(O(R)\)。因此超过 \(R^3\) 的因子至多有 \(O(R/\log R)\) 个，得
\[
 \sum_{m\ne\mathrm{root}}q_m\ll R^5/\log R.
\]
由 \(d_m\asymp R^7\)，非根绝对投影和为 \(O(1/(R^2\log R))\)，根系数也相应缩小。先使用九点向量再取整，表达 \(140\delta\) 的总高度改善为 \(O(R^6|\delta|+R^5/\log R)\)，前提是 \(L_R\delta\) 为整数。

## 上界

直接使用九点组合中的 \(W\)，取 \(2^r\in(R/32,R/16]\)。令 \(U=(r+1)W(2^r)-rW(2^{r+1})\)。有 \(L_R U\) 为整数，\(|U-1125\gamma|\ll R^{-6}\log R\)。用 \(140sU\) 作为初始向量，剩余投影 \(140(a-sU)\) 由上段修正即可。
