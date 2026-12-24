# 二倍伸缩显式权重的 Gregory 有符号余项

取[正积分构造](gamma_ein_scale_real_zh.md)的实权重 v，或满足 \(\|w-v\|_1=o(1)\) 的归一化逐素数解 w。对 \(N\ge 2d\)，记 S 为[Gregory 截断](gamma_cm_gregorysmall_zh.md)中直接使用归一化权重时的截断和。则当 d 趋于无穷时一致有
\[
 \gamma+S=-(1+o(1))\,\frac{d h_d}{N\log^2 N}
 \int_0^1 \frac{-\log(1-ud/N)}{ud/N}\,du .
\]
因此对最小质量 D 的近似取整解，若要 \(D|\gamma+S|\to0\)，必须 \(N\log^2 N/(D d h_d)\to\infty\)。这比[绝对余项的一般限制](gamma_ein_scale_gregory_zh.md)更强，但仅针对这一族权重。

## 主项

简记 \(B(y)=\sum_{r<d} h_r y^r\)，令 \(s=(1-t)/t\)。由 v 的系数式
\[
 C(-s)=1-B(1+s)-sB(1-s^2).
\]
写 \(K_N(t)=\sum_{j\ge0}t^j/(N+j)\)，\(W(t)=1/(\log^2 s+\pi^2)\)，则一致于 \(0\le r\le N/2\)，
\[
 J_r=\int_0^1 t^{N-r-2}K_N(t) W(t)\,dt
 =\frac{F(r/N)+o(1)}{N\log^2 N},\qquad
 F(x)=\int_0^\infty\frac{dy}{(1+y)(1-x+y)}
 =\frac{-\log(1-x)}x.
\]
其中 \(F(0)=1\)。事实上去掉 W 时积分恰为
\(\sum_{j\ge0}1/((N+j)(N-r-1+j))\)，按 Riemann 和得主项。只需验证 \((\log N)^2 W\) 可换为 1。取 \(u=N(1-t)\)，在 \(u\le\sqrt N\) 此因子一致有界且在各固定正 u 趋于 1。又
\[
 K_N(t)\le 1/N+\int_0^\infty e^{-uy}\frac{dy}{1+y}
 \ll 1+|\log u|\quad(0<u\le1),
\]
当 \(u\ge1\) 用 \(K_N\le1/u\)。乘以 \(t^{N-r-2}\le e^{-u/3}\) 即可用支配收敛，\(u>\sqrt N\) 的尾部可直接舍去。由 \(h_r/h_d\to1\) 在 \(\epsilon d\le r\le d\) 一致成立，故 \(J_0-\sum_{r<d}h_r J_r\) 给出所示主项。

## 其余项

含 s 的部分去掉 \(K_NW\) 后，其绝对值上界为
\[
 h_d (1-t)\sum_{r<d} t^{N-2r-3}|2t-1|^r.
\]
在 \(t\ge1/2\) 上用 \(2t-1\le t^2\)，再用 \((1-t)K_N(t)\le1/N\)，得到积分 \(O(d h_d/N^2)\)。在 \(t\le1/2\) 上对 t 的幂求和，得上界 \((4/3) h_d(1-t)t^{N-2d-1}\)。利用 \(W(t)/t\) 在此可积，这一段积分为 \(O(h_d 2^{2d-N}/N)\)。两者均为低阶项。

若权重有绝对值和为 \(\epsilon\) 的扰动，则被积多项式扰动至多 \(\epsilon t^N\) 在右半段成立，左半段用 \(\epsilon t^{N-2d+1}\) 即可。扰动对积分的影响为
\(O(\epsilon (J_0+2^{2d-N}/N))\)，结论保持成立。
