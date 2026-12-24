# 两个整数变量的消矩与正性

取 \(m=3^j,\ h\ge0,\ H=3^h,\ 1\le K\le m\)，令 \(N=12Hm^2\)，\(e_a=x^{a-1}\)。以下构造同时具有
\[
 L=1,\quad \sum c_a\log a=0,\quad
 M_1=\cdots=M_K=0,\quad C(-s)>0\quad(s>0),
\]
\[
 Hm^2\le a\le9Hm^2,\quad \log\|C\|_1=O(m+\log(h+2)),\quad
 0<\gamma+S_N\le e^{-\Omega(N)} .
\]
最后的误差界取 \(m\to\infty\)。这能达到[中心系数必要条件](gamma_cm_gregoryblaschke_zh.md)所要求的量级，例如取 \(K=m,\ H\asymp m\log m\)。尚未得到截断和的整性。

## 第一步

以 \(U_i,\ m\le i\le m+K\) 表示在这些节点上用 K 次插值取 0 处值的权重，故
\[
 U_{m+r}=(-1)^r\binom{m+r-1}r\binom{m+K}{K-r},\qquad
 \sum U_i=1,\quad \sum U_i i^l=0\ (1\le l\le K).
\]
在二元数组上使用下标 \(a=Hi j'\)，把对应位置的权重加到 \(e_a\)。令 \(\delta_i\) 为集中在 i 的单位质量。取
\[
 B= U\otimes\delta_m+\delta_m\otimes U-U\otimes U+
 (h+2j)U\otimes(\delta_m-\delta_{3m}).
\]
每一项有一个 U 因子，故正次矩消失。前三项的两个边际都是 \(\delta_m\)，对数为 \((h+2j)\log3\)，最后一项恰好抵消。系数总和为 1。

## 第二步

在 \(m,\ldots,3m\) 上置 \(V_{m+r}=(-1)^r\binom{2m}r\)，取 \(D=V\otimes V\)。它的两个边际均为零，且消去小于 \(2m\) 的全部矩。评价 \(D(-s)\) 时，每一项符号均为正，唯一例外是两个下标都为偶数。用各项绝对值
\[
 |V_i V_{j'}|s^{Hi j'-1}
\]
归一化为概率分布。固定 \(j'\)，i 为偶数的条件概率至多为 \(1/2\)，因为 m 为奇数且 \((1-s^{Hj'})^{2m}\ge0\)。交换两变量可得 \(j'\) 为偶数的边际概率也至多为 \(1/2\)。故负贡献不超过全部绝对值的四分之一，从而
\[
 D(-s)\ge\tfrac12\max(s^{Hm^2-1},s^{9Hm^2-1}).
\]
取 \(C=B+4\|B\|_1D\)，即有严格正性。前三个条件未改变。系数界由二项式估计即得。因所有下标处在 N 的 \(1/12\) 和 \(3/4\) 之间，Beta 积分给出指数精度。

## 二进条件仍然失败

\(C(1)=1\) 使 \(C(-1)\) 为奇数。要由此直接排除整性，仍需核对当前 N 的二进调和余数；可让 N 在 \([12Hm^2,13Hm^2]\) 中选择，以上构造不变且仍有指数精度。由[中点下界](gamma_cm_gregorymidpoint_zh.md)，除相对比例趋于零的长度外，分母的二进对数至少为 \(N-O(\log^2 N)\)。
