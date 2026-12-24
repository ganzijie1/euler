# 保留正矩和第二位同余的显式解析变形

设
\[
 P(t)=c\frac{1+2t}{(1+t^2/16)^3},\qquad H(t)=P(t)e^{-t}-c,\qquad
 f_c=f\exp(-H),\qquad G_c=f_c^{\langle-1\rangle}.
\]
对绝对值充分小的有理数 c，\(G_c\) 具有[正矩表示](gamma_cm_dickmanpick_zh.md)，端点为 \(b=e^{\gamma-c}\)，并在所有充分大的素数处满足[第二位同余](gamma_cm_dickmansecond_zh.md)。

## 同余

记 \(V=\exp(H(g))\)。由[指数变换](gamma_cm_dickmanjet_zh.md)得
\[
 \mathcal T(H(g))=H(g(Y))-pX P(g(Y))e^{-g(Y)}\pmod{p^2}.
\]
这里 \(H'(0)=c\)。对变换后 p 整、常数项为零的级数 B，如果
\((pq)!p^q[y^{pq}]B\in p\mathbb Z_p\) 对全部正 q 成立，那么
\[
 \mathcal T(e^B)=(1+pX[y]B)\exp(\mathcal T(B))\pmod{p^2}.
\]
右边对 y 零次部分按除幂展开。确实，[单项式证明](gamma_cm_dickmanjet_zh.md)中 d 为 0 时，m 次乘积的赋值下界改为 \(m-v_p(m!)\)，当 \(m\ge2\) 仍至少为 2，m 为 1 的贡献直接保留。

因而
\[
 \mathcal T(V)=V(Y)(1-pXH(g(Y)))\pmod{p^2}.
\]
将此式代入 \(n[y^n]G_c=[y^n](Dg)V^n\)，取 \(n=pq+d,\ 1\le d<p\)。与[乘因子公式](gamma_cm_dickmantwist_zh.md)相比，\(V^n=V^d(1+pq H(g))\bmod(p^2,y^p)\) 的修正项被 \(-pdXH(g(Y))\) 恰好抵消，因为提取 \(y^d X^{[q]}\) 时，X 在这项上给出 \(q d^{q-1}\)，而无 X 时给出 \(d^q\)。于是第二位同余成立。

## 正矩

写 \(w=a+iu,\ 0<u<\pi\)，令
\[
 L_c(w)=\log f_c(w)+\gamma-c=L_0(w)-P(w)e^{-w},
 \qquad L_c'(w)=e^{-w}Q(w)/w,\quad Q=1+w(P-P').
\]
P 的极点在闭条带外，且 \(Q-1\) 一致为 \(O(|c|)\)。选取小 c 使 Q 在闭条带上位于以 1 为中心、半径 \(1/2\) 的圆内。由实轴上 \(Q'/Q\) 为实，及垂直线段上 \((Q'/Q)'=O(|c|/(1+a^2))\)，得到
\[
 \partial_a\arg L_c'(w)=\frac{u}{a^2+u^2}+\Im(Q'/Q)>0.
\]
固定 u 时其辐角由 \(-u-\pi\) 增至 \(-u\)。故 \(\Im L_c\) 沿水平线有唯一极大点，且在此点 \(\Re L_c'<0\)，极大值随 u 严格递减。极大点在 \(u\to0\) 时趋于负实轴上有限的非零点。具体地，在 \(a=-2,-1/2\) 两处，\((\arg L_c'+\pi)/u\) 的极限分别为 \(-1+1/|a|+O(|c|)\)，异号，故极大值趋于 \(\pi\)。在 \(u\to\pi\) 时极大点趋于正无穷，因为上边界辐角在有限点严格小于 \(-\pi\)，所以极大值趋零。

两端的水平渐近与原函数相同，扰动量为 \(O(|c|e^{-a}(1+|a|)^{-5})\)。左端在固定 \(0<u<\pi\) 时虚部趋于负无穷，右端趋于 \(0^+\)。在上边界 \(u=\pi\) 上，虚部沿水平方向严格递增至零。由[上半平面反演](gamma_cm_dickmanpick_zh.md)中等值线的计算，\(G_c\) 在上半平面的虚部介于 0 和 \(\pi\)，正实边界的虚部从 \(e^{c-\gamma}\) 起由 \(\pi\) 严格递减至 0。因此 Poisson 公式给出所需正矩。

[系数检查](verify_gamma_cm_dickmanfamily.py) 对三个参数共核对 1743 组同余。这些检查只涉及算术部分。此族把 \(\gamma\) 平移有理数，整个族的无理性命题彼此等价。
