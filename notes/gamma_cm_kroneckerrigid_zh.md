# 达到阶乘塔下界时的系数位置

沿用[最小平方和](gamma_cm_kroneckerprice_zh.md)，假设 \(y>0\)，且 \(B_m\log m/m\) 的上极限恰为 \(2ey\)。则
\[
 \frac1{\log M}\sum_{m=M}^{M^2}\frac1m
 \left|\frac{\log m}{m} B_m-2ey\right|\to0 .
\]
进一步，按前文在 \(M\le m\le M^2,\ m<\ell\le Am\) 中记录每个整数单位的首次出现层 \(v\)，则对固定 \(\delta>0\)
\[
 \limsup_{M\to\infty}\frac1{\log M}
 \sum_{|\log(\ell/v)-1|\ge\delta}\frac{\log v}{v}\ll_{y,\delta}1/A .
\]
这是因为 \(1/e-(\log t)/t\) 在 \(t\ge1,\ |\log t-1|\ge\delta\) 上有严格正下界。保留前文证明里的这项损失即可得到第二式。对第一式，在分部求和中保留
\(2ey\,m/\log m-B_m\) 的正部。具体地令 \(w_m=(\log m)/m\)，则
\[
 \sum_v w_v\Delta F(v)
 \le \tfrac12w_{M^2}B_{M^2}+
 \tfrac12\sum_{m=M}^{M^2-1}(w_m-w_{m+1})B_m+o(1).
\]
利用 \(w_m-w_{m+1}\sim\log m/m^2\)，由达到下界得归一化平均亏损上极限至多 \(O_y(1/A)\)。负部由上极限假设一致趋零，令 \(A\to\infty\) 即得第一式。

## 取 \(y=\gamma\) 时可完全用有理数决定素数集合

取 \(a_j=\lfloor j(2H_{j^2}-H_{j^4})\rfloor\)。由 \(H_n=\log n+\gamma+O(1/n)\)，括号乘 \(j\) 后等于 \(j\gamma+O(1/j)\)。相邻实数差最终严格在 0 与 1 之间，故 \(a_j-a_{j-1}\) 最终为 0 或 1。选取差为 1 的下标对应的素数，有限个初始下标任意，所得相对密度恰为 \(\gamma\)。入选层也可将 \(e\) 换成趋于 \(e\) 的有理截断 \(\sum_{i=0}^{\ell}1/i!\)，不影响极限和最小平方和。
