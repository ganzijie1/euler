# 利用整数频率改进常数

在[频带估计](gamma_cm_logband_zh.md)中，下标为正整数还给出
\[
 \liminf\delta\log K\ \ge\ 2\pi^2\sinh(1/2).
\]

采用前文的子列和极限 \(L,b,Y_0\)，特别有 \(m\delta\to0\)。设
\[
 X(u)=\tanh^2(u/2),\quad t(u)=-\log X(u)\quad (u\in\mathbb R\setminus\{0\}).
\]
\(X\) 在 \(|\Im u|<\pi/2\) 取值于单位圆盘。正实轴上 \(u=u(t)=\log\coth(t/4)\)，取 \(u_0=u(1)\)，则 \(u'(1)=-1/(2\sinh(1/2))\)。选二次多项式
\[
 Q(u)=(\log t)'(u_0)(u-u_0)-C(u-u_0)^2
\]
使 \(Q(u)\le\log t(u)\) 对两条实半轴都成立。这可由局部二阶展开、在零点的正无穷极限和无穷远处的线性增长界取得。

固定 \(\epsilon>0\)。在整条实轴上考虑
\[
 f(u)=\frac{P(X(u))X'(u)}{B m!}
 \exp\!\left((m-1)Q(u)-\epsilon(u-u_0)^2/\delta\right).
\]
负半轴的绝对积分至多 \(e^{-\epsilon u_0^2/\delta}\)，因用 \(t^{m-1}\) 取代第一指数因子后去掉高斯因子正好得到反向概率密度。正半轴相对于原概率密度的比值在 \(T=1+O(\delta)\) 上一致趋于 1，且处处至多 1。因此
\[
 \int_{\mathbb R} f(u)e^{is(u-u_0)/\delta}\,du\to
 \mathbb E e^{is u'(1)Y_0}.
\]

对于固定 \(0<h<\pi/2,\ s>0\)，将积分移至 \(\Im u=h\)。在闭子带中 \(|X'|\ll_h1\)，且 \(1-|X(u)|\gg_h e^{-|\Re u|}\)，由双曲函数公式可见。故
\[
 \frac{|P(X)|}{Bm!}\le K\frac{m}{m!}\sup_{j\ge1}j^m |X|^{j-1}
 \le K\exp(C_hm+m|\Re u|).
\]
第二步用 \(m!\ge(m/e)^m\) 及指数衰减。整指数中的 \((m-1)\Re Q\) 至多 \(O_h(m)\)，高斯项使竖边积分消失。通过配方，移线后积分的模至多
\[
 K\exp\!\left((\epsilon h^2-sh)/\delta+O_h(m)+O(m^2\delta/\epsilon)+O_\epsilon(1)\right).
\]
后面三项均为 \(o(1/\delta)\)。依次让 \(\epsilon\) 充分小、\(h\) 接近 \(\pi/2\)，可知 \(u'(1)Y_0\) 的特征函数支撑在 \([-2L/\pi,2L/\pi]\) 内。负频率由共轭对称得到。应用方差下界和 \(\mathrm{Var}(Y_0)\le1/4\) 即得结论。
