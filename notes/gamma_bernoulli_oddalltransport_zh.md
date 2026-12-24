# 不消去对数时的变化速度

令 \(\lambda\) 为 \(1,\gamma,\log p\)（奇素数）的有理张成空间上的复值有理线性映射。写
\[
 a=\lambda(1),\quad b=\lambda(\gamma),\quad d(n)=\lambda(\log n),\qquad
 U_n=b+d(n)-a f_n .
\]
对每个奇数三倍数 \(N\)，在 \([A,N]\) 的奇节点上取
\[
 L_N=\sup_{w\ne0}\frac{|\sum_n w_n U_n|}{\sqrt{Q(w)}} .
\]
这里允许任意有理列，按稠密性可换成实列。若 \(\limsup L_N^{1/N}\le1\)，则 \(d(n)=c\log n\)。这时有
\[
 \begin{array}{c|c}
 \text{条件}&L_N\\ \hline
 c\ne a & \asymp N^2\log N\\
 c=a,\ b\ne a\gamma & \asymp N^2\\
 c=a,\ b=a\gamma & O(1).
 \end{array}
\]

## 排除一般的完全加性变化

令 \(F_n=\gamma+\log n-f_n\)，则 \(U_n=b-a\gamma+d(n)-a\log n+aF_n\)。由[有理矩阵的尾部界](gamma_bernoulli_oddrational_zh.md)，\(F\) 的对偶范数有界，此处直接用 \(F_n=\int e^{-nx}g(x)dx\)，无须赋值约束。常数列与对数列的对偶范数为多项式增长，见下段。故对 \(d\) 也有次指数对偶范数。

固定奇数 \(p\ge5\)。取大整数 \(T\)，在 \([T,3pT]\) 上选 \(k=\lfloor c_p T\rfloor\)，其中 \(c_p>0\) 充分小。每段 \(k\) 阶步长 2 的差分都可放进一个端点为 \(O_p(T)\) 的窗口。其范数至多
\[
 \left(\int_0^\infty x e^{-2Tx}(2x)^{2k}dx\right)^{1/2}
 =\frac{\sqrt{(2k+1)!}}{2T^{k+1}} .
\]
故 \(d\) 的这些差分至多为 \(e^{o(T)}(3c_p)^k\)。为了容纳右端的插值窗口可把上端放大至 \(4pT\)。

照[有限区间证明](gamma_bernoulli_oddfinite_zh.md)，比较三倍及 \(p\) 倍插值。每次移动至多 \(pk\) 步，二项式因子至多 \(2^{pk}\)，插回原点附近的因子至多 \(2^k\)。取 \(3c_p2^{p+1}<1/2\) 即得两个伸缩等式的误差指数小。起点取奇数 \(T\)，积分区间分别为 \([T,pT]\) 与 \([T,3T]\)，对 \(dx/x\) 积分给 \(d(3)\log p=d(p)\log3\)。对全部 \(p\) 成立，故有结论。

## 端点测试

令 \(W(x)=\sum w_ne^{-nx}\)。由 Markov 界，
\[
 |W(0)|\ll N^2\sqrt Q,\quad
 \sum w_n\log n=2\log N\,W(0)+O(N^2\sqrt Q).
\]
第二式用 Frullani 积分，在 \(x=N^{-2}\) 处分开，前段用导数界，后段对 \(W(x)/x\) 用 Cauchy–Schwarz。取[端点多项式](gamma_bernoulli_oddendpoint_zh.md)给出的 \(W=e^{-Ax}Q_*(e^{-2x})\)，其中 \(Q_*(1)=1\)，次数取固定小比例的 \(N\)，有 \(\sqrt{Q(w)}\ll N^{-2}\)。于是这一列的对数和为 \(2\log N+O(1)\)。代入 \(U\) 得上下界。

因此若要求 \(L_N=o(N^2)\)，则 \(\lambda\) 必等于通常嵌入乘以 \(a\)。改变 \(\gamma\) 同时固定所有对数和 1 的映射若存在，在这里恰有 \(N^2\) 级代价。该结论仍未构造出这样的映射。
