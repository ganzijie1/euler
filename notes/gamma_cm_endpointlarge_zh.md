# 近最低次数时的系数下界

用[次数与高度](gamma_cm_endpointheight_zh.md)记号。设 \(j_0\) 为 \(J_0\) 的首个正零点，\(D=j_0\sqrt{R\log R/2}\)。在 \(R\to\infty\) 且 \(N/D\to a<\infty\) 时，
\[
 a\ge1,\qquad \liminf\frac{\log L}{N}\ge
 \Phi(1/a),\quad
 \Phi(t)=(1+t)\log(1+t)+(1-t)\log(1-t).
\]
特别在 \(a=1\) 时 \(L\ge 4^{N-o(N)}\)。

第一式是[高斯求积下界](gamma_prevost_gauss_zh.md)。若第二式不成立，取固定 \(0<t<1/a\) 和子列使 \((\log L)/N\le\Phi(t)-c\)。对 \(P/S\) 做移位 Chebyshev 截断，次数 \(d=\lfloor tN\rfloor\)。频率是中心化二项分布，对 \(x^j\) 的频率 \(K\)，
\[
 \mathbb E e^{uK}=\cosh^{2j}(u/2)\le\cosh^{2N}(u/2).
\]
用 \(u=\log((1+t)/(1-t))\) 得 \(\Pr(|K|>d)\le 2e^{-N\Phi(t)}\)。故截断式与一阶导数的误差指数小。加上误差上界并在 1 处归一化，得到非负多项式 \(Q\)，端点值为 1，且
\[
 J(Q)=1/R+O(e^{-c'N}),\quad
 \int_0^1\frac{1-Q(x)}{1-x}dx=\gamma-1/R+O(e^{-c'N}).
\]
高斯下界只使用这两个量及正性，因此仍迫使 \(d\ge(1-o(1))D\)，与 \(ta<1\) 矛盾。
