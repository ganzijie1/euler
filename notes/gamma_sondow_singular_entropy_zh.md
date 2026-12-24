# 经典积分的素数系数矩阵的奇异值指数

沿用[窗口记号](gamma_sondow_weight_inverse_zh.md)，取行数 \(R_n\ge d_n=\lfloor cn/\log n\rfloor\)，\(0<c<2\)，且 \(R_n=o(n)\)。列取全部有关素数。按从大到小排列奇异值，则
\[
 \lim_{n\to\infty}\frac{\log \sigma_{d_n}}n
 =2\mathcal H(a),\qquad
 G(a)=c,\quad G(a)=\left|\bigcup_{k\ge1}\left[\frac{1+a}k,\frac{2-a}k\right]\right|.
\]
这是基于前文逆矩阵估计的推导，尚待独立复核。

## 区间长度

取 \(0\le a<1/2\)，\(K=\lceil(1+a)/(1-2a)\rceil\)。相邻区间从 \(k=K\) 开始重叠，故
\[
 G(a)=(1-2a)H_{K-1}+(2-a)/K .
\]
该函数从 2 连续严格递减到 0。例如 \(c=1\) 时 \(a\approx0.339695\)，指数约为 \(1.281665\)。

## 上界

取 \(a'>a\)，\(a'<1/2\)。删除所有具有倍数位于 \([(1+a')n,(2-a')n]\) 的素数列。按素数定理删除列数为 \((G(a')+o(1))n/\log n\)，因为可以先限制到 \(p>\eta n\)，只剩有限个区间，再令 \(\eta\to0\)。故所删部分的秩小于 \(d_n\)。剩余各项由[计数路径](gamma_sondow_total_positive_zh.md)及 Stirling 公式至多为 \(\exp((2\mathcal H(a')+o(1))n)\)。项数至多多项式量级，算子范数具有相同上界。由奇异值极小极大原理得到所求上界，令 \(a'\downarrow a\)。

## 下界

取 \(0<a''<a\)。具有倍数进入 \([(1+a'')n,(2-a'')n]\) 的素数数量主项常数 \(G(a'')>c\)。按[筛选步骤](gamma_sondow_sharp_window_zh.md)删去靠近零和有限个分界点的小邻域，仍够选 \(d_n\) 列。取前 \(d_n\) 行构成方阵。各最优倍数的熵至少为 \(\mathcal H(a'')\)，故由[逆矩阵估计](gamma_sondow_weight_inverse_zh.md)，此方阵的最小奇异值至少为 \(\exp((2\mathcal H(a'')-o(1))n)\)。增添行和列不会降低第 \(d_n\) 个奇异值。让 \(a''\uparrow a\) 即得。

## 等价的最小值

恰有 \(d_n\) 行时，
\[
 \min_{\max|v_i|=1}\max_p\left|\sum_i v_i a_{n+i,p}\right|
 =\exp((2\mathcal H(a)+o(1))n).
\]
这是因为向量范数之间仅差多项式因子。此处允许实系数。

