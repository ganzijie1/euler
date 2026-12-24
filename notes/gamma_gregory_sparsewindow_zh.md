# 稀疏截断在短区间内能有多少次指数级抵消

对 \(1\le m\le N\) 取实数 \(v_m\)，非零项数 \(1\le s=o(N)\)。令 \(s-1\le J=o(N)\)，同一组权重用于全部 \(0\le j\le J\)，记
\[
 E_j=\sum_m v_m(\gamma+\log m-A_{N+j}(m)),\qquad
 M=\max_m |v_m|\exp(-NH(m/N)).
\]
则除至多 \(s-1\) 个 j 外，
\[
 |E_j|=M\exp(o(N)).
\]
这里 \(H(1)=0\)。甚至可将例外个数换成非零系数 \((-1)^{m-1}v_m\) 按 m 排序后的变号次数。证明使用[变长矩积分](gamma_cm_gregorydensity_zh.md)。

## 热点附近的下界

置
\[
 P(t)=\sum_m(-1)^{m-1}v_m t^{N-m}(1-t)^{m-1}.
\]
单项最大值至多为其熵尺度的 N 的固定次幂倍，可直接在 \((N-m)/(N-1)\) 处求值。由[余项积分](gamma_gregory_sharpsign_zh.md)，第 k 项重算如下。第 \(N+j+i\) 项的核是
\(t^{N+j+i-m-1}(1-t)^{m-1}\psi(t)/(N+j+i)\)，所以
\[
 E_j=\int_0^1 P(t)\psi(t)\sum_{i\ge1}\frac{t^{j+i-1}}{N+j+i}dt .
\]
用 \(\int_0^1\psi(t)/(1-t)dt<\infty\) 得上界。

取达到 M 的 m，记 \(t_*=1-m/N\)。固定充分小的 \(\epsilon>0\)，将 \(t_*\) 限制到 \([\epsilon,1-\epsilon]\) 的最近点 \(t_0\)。对应单项在 \(t_0\) 处的绝对值至少为 \(M e^{-2\epsilon N}\)，由向内移动时仅一个因子可能减小且比值至少 \(1-\epsilon\) 得到。写 \(y=\log((1-t)/t)\)，则 \(P(t)=t^{N-1}Q(y)\)，Q 为有 s 项的实指数和，指数为 \(m-1\)。从 \(y_0\) 出发取步长 \(1/N\) 的 s 个值。对应 Vandermonde 节点 \(z_m=\exp((m-1)/N)\) 在 \([1,e]\)，按序距离至少是位置差除以 N。由 Lagrange 基多项式的系数和界，恢复第 i 个指数项的代价至多为
\[
 (1+e)^{s-1}N^{s-1}/((i-1)!(s-i)!)=\exp(o(N)).
\]
因此在 \(y_0\) 起长度 \(\epsilon\) 的区间上，\(\sup|P|\ge M\exp(-2\epsilon N-o(N))\)。

令 \(I=[a,b]\) 为上述 y 区间对应的 t 区间，\(L=b-a\gg_\epsilon1\)，\(a/b\ge e^{-\epsilon}\)。在 I 内除长度小于 \(L/8\) 的集合外，
\[
 |P(t)|\ge M\exp(-5\epsilon N-o(N)).
\]
因为 y 和 t 的长度比在此区间仅相差一个依赖 \(\epsilon\) 的因子。若有更大的小值集，则在其 y 原像上对 Q 使用 [Turán–Nazarov 不等式，定理 1.1](https://www.impan.pl/shop/publication/transaction/download/product/89801?download.pdf=#page=1)，最大值相对该集合的倍数至多为 \(\exp(\epsilon N)C_\epsilon^s\)。再计入 \(t^{N-1}\) 的变化至多损失 \(\exp(\epsilon N)\)，矛盾。

## 从任意若干阶恢复

用 \(1/(N+j+i)=\int_0^1u^{N+j+i-1}du\)，令 \(x=tu\)，得
\[
 E_j=\int_0^1 x^j\frac{x^N}{1-x}F(x)dx,\qquad F(x)=\int_x^1 P(t)\psi(t)t^{-N-1}dt .
\]
若系数有 d 次变号，Descartes 法则给出 P 在开区间内至多 d 个根。故 F 有至多 \(d+1\) 个单调区间，且 \(F(1)=0\)，变号点个数 \(l\le d\)。取使 \(|E_j|\) 最小的 \(l+1\) 个不同 j，作这些单项式的线性组合 U，在 F 的全部变号点为零，最大系数绝对值归一为一。Descartes 法则保证无额外正根且这些根简单。故
\[
 (l+1)|E|_{(l+1)}\ge\int_0^1\frac{x^N}{1-x}|U(x)F(x)|dx ,
\]
左侧用绝对值的第 \(l+1\) 小项。

在 I 上除去 \(L/8\) 长度后 \(|U|\ge\exp(-o(N))\)，由 \(J=o(N)\) 及[等距分离点的插值界](gamma_cm_gregorydensity_zh.md)即可。又除去 \(L/8\) 长度后，\(|F'|\ge A=c_\epsilon b^{-N} M\exp(-5\epsilon N-o(N))\)。在每个单调区间内，\(|F'|\ge A\) 且 \(|F|\le LA/(16(d+1))\) 的部分长度至多 \(L/(8(d+1))\)。故在至少半个 I 上可以同时用两项下界。积分至少为 \(M\exp(-6\epsilon N-o(N))\)。让 \(\epsilon\) 趋零即得结论。
