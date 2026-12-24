# 指定积分坐标时，多项式高度的下界

沿用[高阶消失积分](gamma_ein_integral_high_zh.md)。令 \(P\in\mathbb Z[t]\) 次数至多 \(k\le2n+1\)，其系数绝对值的最大值为 \(T\)。假设
\[
 0<|B(P)|\le e^{Cn},\qquad |A(P)|\le e^{Cn}
\]
且 \(C\) 固定。则
\[
 \log T\ge (n-k)\log n-O_C(n).
\]
这包括[指数计算](gamma_ein_integral_index_zh.md)中实现固定有理方向的最小正倍数。对 \(k/n\le1-\varepsilon\) 的辅助多项式，达到该倍数要付出超指数的系数代价。

## 行列式

置 \(U_n=F_n(1),\ V_n=F_n(t)\)，其中 \(F_n=A-\gamma B\)。记
\[
 J_n=(n^2p_{n-1}+1)q_n-n^2q_{n-1}p_n .
\]
由[原文引理 1](https://arxiv.org/pdf/1010.1420#page=8)的递推，
\[
 J_1=1,\qquad J_n=n^2 J_{n-1}-(n-1)^2 q_{n-2}.
\]
实际上 \(J_n/(n!)^2\to1/e\)。一种证明是先由 \(q_n\) 的[已知渐近](https://arxiv.org/pdf/1010.1420#page=11)说明递推除以 \((n!)^2\) 后的差绝对可和。记极限为 \(c\)。再由
\[
 \frac{p_{n-1}}{q_{n-1}}-\frac{p_n}{q_n}
 =\frac{J_n-q_n}{n^2 q_{n-1}q_n}
 =(4\pi e c+o(1))n^{-1/2}e^{-4\sqrt n}
\]
对 \(n>N\) 求和。以积分比较，得到 \(p_N/q_N-\gamma=(2\pi e c+o(1))e^{-4\sqrt N}\)。与原文推论 1 对比得 \(c=1/e\)。

## 下降阶乘换元

置 \(W_j=F_n((t)_j)\)，其中 \((t)_j\) 是下降阶乘。将 \(S=(t-1)_j\) 代入移位恒等式，得
\[
 W_{j+2}=2(n-j)W_{j+1}-(n-j)^2 W_j-(-1)^j j!.
\]
所以每个 \(W_j\) 都是 \(U_n,V_n,1\) 的整数线性组合，对应的两坐标也分别满足此式。用递推归纳，三个系数的绝对值均至多 \((5n)^j\)，因所用 \(j\le2n-1\) 且 \(j!\le(2n)^j\)。对普通单项式 \(t^l=\sum_j {l\brace j}(t)_j\)，有 \({l\brace j}\le\binom lj j^{l-j}\)，可先选每块的最小元再分配其余元素。因此可写
\[
 F_n(P)=\alpha U_n+\beta V_n+\chi,\qquad
 \max(|\alpha|,|\beta|,|\chi|)\le (k+1)(8n)^k T
\]
且 \(\alpha,\beta,\chi\) 均为整数。

若 \(\beta=0\)，则 \(B=\alpha q_n\)，与 \(0<|B|\le e^{Cn}\) 矛盾，只需 \(n\) 充分大。因而
\[
 |\chi|=\left|A-\frac{p_n} {q_n}B-\frac{\beta J_n}{q_n}\right|
 \ge \frac{|J_n|}{q_n}-O(e^{Cn}).
\]
第一项的对数为 \(\log n!-2\sqrt n+O(\log n)\)，故得到所述下界。这里使用的是两个坐标的恒等式，全程无需预设 \(\gamma\) 无理。
