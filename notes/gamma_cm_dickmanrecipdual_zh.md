# 相邻差分的整数矩条件

记 \(v_k(n)=n^{-k}-(n+1)^{-k}\)。设实权 w 满足
\[
 \sum_{n\ge1}|w_n|\le d^A,\qquad
 m_k=\sum_n w_n v_k(n)\in\mathbb Z,\quad1\le k\le d,
\]
其中 A 固定。令 \(h=m_d\)。则对充分大 d，有如下限制。

* 若 \(3(k+1)>A\)，则 \(m_k =h\)。
* 若 \(3>A\)，则全部矩为零。
* 若 \(m_k =h\) 对 \(k>j\) 成立而 \(m_j\ne h\)，其中 j 固定，则 \(\sum|w_n|\gg_j d^{3(j+1)}\)。这个次数可达到。

## 证明

对 \(k>C_A\log d\)，有 \(|m_k-w_1|\le d^A 2^{-k}\)，所以这些整数矩全等于同一整数 h。但上述估计只说明 \(w_1\) 非常接近 h，不能由此认定两者相等。

取从高到低的 k，使用[差分局部修正](gamma_cm_dickmanrecipdiff_zh.md) \(U_k\)。若 \(m_i=h\) 对 \(i>k\) 成立，因为 \(U_k(1)=0\) 且首项为 \(t^k\)，有
\[
 m_k-h=\sum_n w_n\Delta U_k(1/n).
\]
在 \(k\le C_A\log d\) 范围，前文导数证明给出
\(\|\Delta U_k\|\le(C(k+3)^2/d^3)^{k+1}\)
（增大绝对常数 C 即可吸收求导中的多项式因子）。故对 \(3(k+1)>A\)，右边模小于 1，得到整数相等。若所有正阶矩均等于 h，再用 \(1-U_0\) 便有 \(|h|\ll d^{A-3}\)。

反向，对 \(Q(0)=0,\deg Q\le d\)，由[反向求和](gamma_cm_dickmanrecipdiff_zh.md)与[倒数集合插值](gamma_cm_dickmanrecipmarkov_zh.md)，
\[
 |[t^j]Q|\le C_j d^{3(j+1)}\|\Delta Q\|_E.
\]
在前 \(4096d^3\) 个节点上即可取到右侧的最大值，按[有限归约](gamma_cm_dickmanrecipfinite_zh.md)对纯多项式差分的证明，插值误差此时为零。有限维 Hahn–Banach 延拓给出相应权重，矩为 \(m_i=\mathbf1_{i=j}\)，范数 \(O_j(d^{3(j+1)})\)。同理 \(Q(1)\) 的权重给出全 1 矩和 \(O(d^3)\) 的范数。

## 对目标对数的作用

写 \(g(t)=\log(1+t)-t/(1+t)\)，\(F(1/n)=H_n-\log n-\gamma\)。用[光滑多项式逼近](gamma_cm_dickmanrecipinteger_zh.md)，因为矩与权重仅多项式增长，对每个固定 B，
\[
 \sum_n w_n g(1/n)=h(1-\gamma)+
 \sum_{1\le j\le A/3-1}(m_j-h)[t^j]F+O_{A,B}(d^{-B}).
\]
因此有限个低阶 Bernoulli 系数之外只剩一个共同的整数方向。
