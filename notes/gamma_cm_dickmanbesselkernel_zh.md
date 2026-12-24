# 三个平均值消元后的正核

对两个不同素数 p 和 l，记 \(f(t)=1/(e^t-1)\)，
\[
 A_q(t)=\frac1{\varphi(q)}
 \sum_{(a,q)=1,\ 1\le a\le q}\frac{e^{-at/q}}{1-e^{-t}}.
\]
由[平均公式](gamma_cm_dickmanbesselaverage_zh.md)，\(T_q-\gamma\) 是 \(A_q-A_1\) 的积分。把 \(T_p+T_l-T_{pl}-\gamma\) 的消元移进积分得
\[
 (p-1)(l-1)(A_p+A_l-A_{pl}-A_1)
 =l f(t/p)+p f(t/l)-f(t/(pl))-pl f(t)=pl\,G'(t),
\]
\[
 G(t)=\log\frac{(1-e^{-t/p})(1-e^{-t/l})}{(1-e^{-t})(1-e^{-t/(pl)})}.
\]
G 的两端极限均为 0，中间严格为正。事实上令 \(g(v)=\log(1-e^{-e^v})\)，则 \(g'(v)=e^v/(e^{e^v}-1)\) 严格递减，且 G 是 g 的负二阶混合差分。

对 \(\Re s>0\) 展开对数，得到
\[
 \int_0^\infty t^{s-1}G(t)dt
 =\Gamma(s)\zeta(1+s)(p^s-1)(l^s-1).
\]
因 G 在零点为 \(O(t)\)，在无穷远指数下降，左端在 0 附近解析。令 \(P=\log p,\ L=\log l\)。利用
\(\Gamma(1+s)=1-\gamma s+O(s^2)\)，
\(s\zeta(1+s)=1+\gamma s+O(s^2)\)，得
\[
 \int_0^\infty G(t)\frac{dt}{t}=PL,\qquad
 \int_0^\infty G(t)\log t\frac{dt}{t}=PL(P+L)/2.
\]
因此严格正核所给的概率分布中，对数均值只含两个尺度。Gamma 因子与 zeta 因子的一阶项抵消。
