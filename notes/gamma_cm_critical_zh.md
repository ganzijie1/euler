# 保持矩时使误差归零的最小系数

沿用[有理投影](gamma_cm_image_zh.md)与[倍增鞍点](gamma_cm_pair_den_zh.md)，固定 \(0<\alpha<1/5,\ m=\lfloor\alpha n\rfloor\)。设
\[
 S=\sum_{k=n+m+1}^{2n}U_k,\quad
 H_n=(\gamma-A)/S,\quad
 C_\alpha=\int_{1+\alpha}^2\frac{ds}{s^2+y_\alpha^2},
\]
其中 \(y_\alpha\) 是鞍点。这一页的 \(H_n\) 表示比值。则
\[
 H_n\sim \frac{3}{2\log 2\, C_\alpha} n\log n .
\]
因 \(U_k>0\)，将 \(A\) 调到 \(\gamma\) 所需的实系数最大绝对值的最小值恰为 \(H_n\)。若 \(\gamma\) 有理，限制系数到 \(Q^{-1}\mathbb Z\) 后，该最小值仍在 \([H_n,H_n+M/(2Q)]\) 内，后一个误差为 \(e^{-\Omega(n^2)}\)。这是[投影中的同余取整](gamma_cm_image_zh.md)直接给出的。

## 证明

以 \(B(t^2/n^2)2tf(t)\,dt/n^2\) 归一化为概率测度，其中 \(B,f\) 分别是倍增余项因子和 Binet 因子。由严格极小点及尾部估计，\(t/n\) 在 \(y_\alpha\) 的任意固定邻域外概率指数小。相对于这个未归一化的测度，\(S\) 的被积因子为
\[
 (1-f(2t)/f(t))\sum_{k=n+m+1}^{2n}\frac{1}{k^2+t^2}.
\]
乘以 \(n\) 后一致有界，且在 \(t/n\) 的任意正紧区间上与相应积分的差一致趋于零，故归一化后均值渐近于 \(C_\alpha/n\)。

另一方面，\(\gamma-A\) 对应的因子为 \(L(Pq)\)。写 \(u=t^2/n^2\)。在正紧区间上，\(b\) 一致指数小，因而
\[
 L(Pq)=\ell+\log_4 m+O(1).
\]
为验证此式，对于 \(1\le r\le\lfloor\log_4 m\rfloor\)，有 \(P(4^{-r})\le\exp(-(m+1)4^{-r})\)，总和有界。更高下标各项按 \(O((m+1+u)4^{-r})\) 求和也有界。下标零贡献至多 1。正紧区间以外由原有对数上界与指数尾界可忽略。代入 \(\ell=\log_2 n\) 即得结论。

