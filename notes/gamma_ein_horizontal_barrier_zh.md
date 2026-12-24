# 把矩阵指数直接截断后的有理性检验

假设 \(\gamma=c\in\mathbb Q\)。结合[指数矩阵误差](gamma_ein_horizontal_entrysharp_zh.md)和[素数带分母](gamma_ein_horizontal_taylorbands_zh.md)，若 \(k=o(n)\) 且
\[
 \liminf_{n\to\infty}\frac{k\log n}{n}>\log4 ,
\]
则
\[
 S_{n,k}-n\sim\frac{1}{2\log n\binom{2n}n},\qquad
 \operatorname{den}(S_{n,k})|S_{n,k}-n|\to\infty .
\]
事实上取固定 \(a>\log4\) 低于上述下极限。由 \(\|M-cI\|_\infty=O(\log n)\)，指数余项至多为
\[
 2\left(\frac{e C\log n}{k+1}\right)^{k+1}
 \le \exp((-a+o(1))n).
\]
这比首项误差小。分母下界为 \(\exp((1-o(1))nk)\)，故结论成立。只在这一截断范围内排除了直接清分母取矛盾的做法。

对任意固定实 c，\(e^{-c}(e^M)_{00}/n\to e^{\gamma-c}\)。若能对每个固定有理 c 在无穷多个 n 上独立证明
\[
 \left|e^{-c}(e^M)_{00}-n\right|\ge \exp(-(\log4-\delta)n)
\]
其中 \(\delta>0\)，就能排除此候选。有限维的非零性本身没有给出这个量级。
