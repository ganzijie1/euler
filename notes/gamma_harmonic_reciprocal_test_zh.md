# 带倒数项的调和数检验

下文引用 [OpenAI 曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)。取 \(0<\epsilon<1/9\)。设 \(H_j=\sum_{i=1}^j1/i,\ h_j=H_j-1/(2j)\)。对 \(p=2,3\)，令 \(l\) 为使 \(M=p^l\ge n^2\) 的最小非负指数。定义有理数
\[
 R_p(n,m)=m h_M+(n-lm)(h_{pM}-h_M).
\]
则 \(\gamma\) 无理等价于无穷多个正整数 \(n\) 满足
\[
 \min_{\substack{p=2,3,\ 1\le |m|\le n\\s=\pm1}}
 \left\|R_p(n,m)-\frac{s}{n}\right\|<n^{-1-\epsilon}.
\]
这里 \(\|\cdot\|\) 表示离最近整数的距离。检验引入的倒数项把目标放在距离整数约 \(1/n\) 的位置。

## 若 \(\gamma\) 有理

调和数渐近式给出
\[
 R_p(n,m)=n\log p+m\gamma+O((\log n)/n^3)
\]
对允许的 \(m\) 一致。若 \(\gamma\) 有理，则 \(m\gamma\) 模 1 只取有限多个有理值。由[二次单项式的反幂修正估计](gamma_ein_hp_difference_all_phase_zh.md)，对固定有理数 \(b\)，有
\[
 \|n\log p+b-s/n\|>n^{-1-\epsilon/2}
\]
对充分大的 \(n\) 成立，因为 \(\log p\) 是超越的曲线周期。故只能有有限多次命中。

## 若 \(\gamma\) 无理

取 \(A>4\) 满足 \(\epsilon<1/(2A+1)\)。令 \(V\) 为 \(\gamma\) 的一个收敛分母减 1，\(U=\lfloor V^A\rfloor\)。对两个 \(p\) 各自将点
\[
 i\log p+j\gamma\bmod 1,\qquad 0\le i\le U,\quad0\le j\le V
\]
在圆上排序。两个相邻点的差给出
\[
 t_p=u_p\log p+v_p\gamma-w_p,\quad
 |t_p|\le1/(UV),\quad |u_p|\le U,\quad |v_p|\le V .
\]
差向量非零。由连分数的最佳逼近性质，\(1\le|v|\le V\) 时 \(\|v\gamma\|>1/(2V+2)\)，故 \(u_p\ne0\)，可令 \(u_p>0\)。由子空间定理的二维推论 \(\|u\log p\|\gg_\eta u^{-1-\eta}\)，取 \(A\eta<1\)，知 \(v_p\ne0\)。若某个 \(p\) 有严格等于零的关系，则对它总是选固定的这一组整数。

至少有一个 \(p\) 满足 \(u_p>V\)。否则消去 \(\gamma\) 得
\[
 |v_3u_2\log 2-v_2u_3\log 3-(v_3w_2-v_2w_3)|\le 2/U .
\]
左边的三个整数系数为 \(O(V^2)\)，前两个非零。\(1,\log 2,\log 3\) 有理线性无关，由三维子空间定理得左边至少为 \(V^{-4-o(1)}\)。这里用通常的降维推论，若违反，有无穷多点在固定真有理子空间内，换整数基后对限制的线性型再用低维结论，最终由有理线性无关排除。这与 \(A>4\) 矛盾。

选 \(u=u_p>V\)，则 \(t=t_p\ne0\) 因为严格等于零时已选固定关系。取 \(L\) 为 \((u|t|)^{-1/2}\) 的最近整数，令
\[
 n=Lu,\qquad m=Lv_p,\qquad s=\operatorname{sgn}(t).
\]
于是 \(1\le |m|\le n\)，\(L\gg\sqrt V\)，\(n\le LV^A\ll L^{2A+1}\)。利用取整误差，
\[
 \left|n\log p+m\gamma-Lw_p-\frac{s}{n}\right|
 =\frac{|L^2u|t|-1|}{n}\ll \frac1{nL}.
\]
结合调和数误差及 \(\epsilon<1/(2A+1)\)，即得无穷多个命中。

本检验仍缺少独立于 \(\gamma\) 无理性的无穷多次命中证明。上述构造明确使用了收敛分母无界。
