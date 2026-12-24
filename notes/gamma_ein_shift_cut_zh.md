# 积分绝对误差对两端整数系数的限制

沿用[可达步长](gamma_ein_shift_mesh_zh.md)的整除与对数相消条件，允许总质量 B。写
\[
 P(X)=\sum_{x=1}^N u_x X^x,\quad F(t)=\sum_{k=0}^m(-1)^k M_k t^k/k!
 =\sum_{j=0}^m v_j(1-t)^j .
\]
两者均为整系数。置 \(R(t)=P(e^{-t})-\mathbf1_{0<t<1}F(t)\)，则
\[
 \int_0^\infty R(t)\frac{dt}{t}=T-B\gamma,\qquad
 E=\int_0^\infty |R(t)|\frac{dt}{t}.
\]
零点处余项为 \(O(t^{m+1})\)。等式来自
\(\int_0^\infty(e^{-xt}-\mathbf1_{t<1})dt/t=-\gamma-\log x\)
与对数相消。前者也可由 \(\Gamma(s)x^{-s}-1/s\) 在零处取极限得到。

## 必要条件

若 \(N\le C m^2,\ E\le e^{-\lambda m}\)，其中 \(C,\lambda>0\) 固定，则任给 \(0<\eta<\lambda/2\)，充分大的 m 有
\[
 u_j=v_j=0\qquad (0\le j\le\eta m/\log m),\quad u_0:=0.
\]
特别地，同号余项要使 \(L_m|T-B\gamma|\to0\)，必须满足上述每个 \(\eta<1/2\) 的消失条件。

令 \(a=e^{-1}\)。变量替换给出 \(\int_0^a |P|\,dX\le E\)，因为 \(X\log(1/X)\le1\)。对长度 h 上次数不超过 d 的多项式，最大模不超过绝对积分乘 \(8(d+1)^2/h\)，由一阶 Markov 不等式在最大值附近取半高区间即得。因此 \(\|P\|_{[0,a]}\ll (N+1)^2 E\)。

取 \(h=c/m^2\)，其中 \(0<c<1\) 固定。由 Chebyshev 外推，在 \(1-h\le t\le1\) 有
\[
 |P(e^{-t})|\le \|P\|_{[0,a]}\exp(N\,\operatorname{arcosh}(2e^h-1))
 \le \|P\|_{[0,a]}\exp(3C\sqrt c\,m)
\]
对充分大的 m 成立。故该段上 F 的绝对积分至多 \(E+h\sup|P(e^{-t})|\)，再用半高区间估计，得到
\(\|F\|_{[1-h,1]}\le\exp((-\lambda+3C\sqrt c)m+O_c(\log m))\)。

长度 l 的区间端点处，多项式的 j 阶 Taylor 系数至多
\[
 \|Q\|_\infty (4d^2/l)^j/(2j)! .
\]
事实上在 Chebyshev 极值节点插值，右端点的各 Lagrange 基函数的 j 阶导数符号交替或为零（从右向左编号，展开各线性因子），故极值由 Chebyshev 多项式达到。用其微分方程在 1 处逐次求导即可得界。左端点由反射得到。对 P 取 \((d,l)=(N,a)\)，对 F 取 \((m,h)\)。两者放大因子对所述 j 一致至多 \(\exp((2\eta+o(1))m)\)，由阶乘估计可见。取 \(3C\sqrt c<\lambda-2\eta\)，整数性即得结论。

这个限制只控制绝对积分。若余项变号，带符号的积分仍有可能更小。
