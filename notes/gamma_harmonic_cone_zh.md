# 给定系数比例的调和数判据

沿用[短调和数](gamma_harmonic_reciprocal_short_zh.md)的有理数 \(a_n,g_n\)。取任意固定的非空开区间 \(I\subset(0,1)\)。在所引曲线周期定理下，\(\gamma\) 无理等价于
\[
 \liminf_{n\to\infty} n^{\sqrt5-1}
 \min_{\substack{m/n\in I,\ j\in\{1,2\}\\s\in\{-1,1\}}}
 \|n a_n+m g_n^j-s/n\|=0 .
\]
若 \(\gamma\) 有理，上式的序列趋于正无穷，由[反幂估计](gamma_ein_hp_difference_all_phase_zh.md)及 \(O(n^{-2})\) 截断误差即得。

若 \(\gamma\) 无理，选择前文给出的 \(j\)，令 \(\alpha=\log2,\ \beta=\gamma^j\)，则 \(1,\alpha,\beta\) 有理线性无关。取 \(I\) 中两个不同的有理数 \(b_1/a_1', b_2/a_2'\)，分子分母都为正。对
\[
 a_1'\alpha+b_1\beta,\qquad a_2'\alpha+b_2\beta
\]
应用 [Schmidt 正系数定理，见 Roy 文中 Theorem A](https://arxiv.org/pdf/1607.00576#page=1)。令 \(\varphi=(1+\sqrt5)/2\)，则可取正整数 \(x_1,x_2\) 及整数 \(w\)，使
\[
 u=a_1'x_1+a_2'x_2\to\infty,\quad v=b_1x_1+b_2x_2,\quad
 t=u\alpha+v\beta-w,\quad 0<|t|=o(u^{-\varphi}).
\]
由加权平均 \(v/u\in I\)。令 \(L\) 为 \((u|t|)^{-1/2}\) 的最近整数，\(n=Lu,\ m=Lv,\ s=\operatorname{sgn}(t)\)。则
\[
 L/u^{(\varphi-1)/2}\to\infty,\qquad
 L/n^{\sqrt5-2}\to\infty,\qquad
 |Lt-s/n|\ll1/(nL).
\]
这里用到 \((\varphi-1)/(\varphi+1)=\sqrt5-2\)。代回调和数近似即得结论。

该论证还允许在逆向构造中把 \(a_n,g_n\) 换成对 \(\log2,\gamma\) 误差为 \(O(n^{-3})\) 的任意近似。正系数定理的线性无关假设依然关键。若 \(\gamma\) 有理，两个幂次都无法应用这一步。
