# 短向量投影的数值门槛

用[不同阶叠加](gamma_jacobi_band_zh.md)的记号，把两个幂指数改成 \(1/2<\alpha<\beta<2/3\)。取 \(H=\lceil N^\alpha\rceil,\ B=\lfloor N^\beta\rfloor\)。下文证明
\[
 \operatorname{dist}_J(Q_N,V)=o(1),
\]
且若 \(\gamma\) 有理，则
\[
 \liminf_N\frac{\operatorname{dist}_J(Q_N,V_{\rm small})}{J(Q_N)}
 \ge\frac{\alpha^{-1}-\beta^{-1}}
 {\sqrt{(\beta-\alpha)((2\alpha-1)^{-3}-1)/3}}.
\]
例如取 \(\alpha=3/5,\beta=13/20\) 得下界大于 \(0.089\)。

## 叠加误差

沿用前文的密度 \(f_h\)。先估计
\[
 \left\|\sum_{h=H}^B |f'_h|/h\right\|_{L^2((1+e^{-x})dx)}\ll\sqrt B.
\]
由负二项级数 \(\sum f_h/h\le1\)，逐点 Cauchy 后只需对每个 \(h\) 积分 \(|f_h'|^2/(hf_h)\)，这由前文 beta 方差估计一致有界。各 \(Z\) 随 \(h\) 改变，但均被 \(B+2\) 个参数 \(N/32\) 的独立指数变量之和 \(Z_*\) 随机控制。对 \(f_h(x+Z)-f_h(x)\) 用导数绝对值的积分，再求和，由平移界得总误差至多
\[
 O(\sqrt B)\int_0^\infty e^{u/2}\Pr(Z_*>u)\,du
 =O(B^{3/2}/N)=o(1).
\]

为比较 \(Q_N,T_N\)，设 \(q_h=g_{h,N-h+1}/h\)，\(t_h=g_{h,N+2}/h\)。逐项相邻 beta 密度的平方根在 \(L^2(dy/y)\) 下的距离至多为
\(O(\sqrt h/N)/\sqrt h=O(1/N)\)，由 \(|\sqrt u-1|\le |u-1|\) 与前文方差公式可知。故
\[
 \int\sum_{h=H}^B|\sqrt{q_h}-\sqrt{t_h}|^2dy/y\ll B^3/N^2.
\]
又 \(\sum(\sqrt{q_h}+\sqrt{t_h})^2\le2(Q_N+T_N)\ll1\)，所以 \(J(Q_N-T_N)=o(1)\)。

## 权函数及目标的首项

令 \(y_0=H^2/(100N^2)\)。在 \(y_0\le y\le1/2\) 一致有
\[
 Ny\omega_N(y)=\frac{1+o(1)}{\log^2(Ny)} .
\]
事实上取密度 \((N+1)v^N\)，除去 \(|\log(N(1-v))|>\sqrt{\log N}\) 的事件，其概率为 \(o(\log^{-2}N)\)，余下分母中对数的绝对值与 \(\log(Ny)\) 相差 \(O(\sqrt{\log N})\)。对 \(y>1/2\) 用前文的界，指数 \(0.99\) 可取任意大于 \(2-2\alpha\) 且小于 1 的固定数。对 \(y<y_0\) 用高阶 Markov 界。因此在 \(y^H\) 整除的 \(N\) 次以下多项式上
\[
 |E(R)|\le \left(\sqrt{((2\alpha-1)^{-3}-1)/3}+o(1)\right)
 \frac{J(R)}{N\log^{3/2}N}.
\]

\(Q_N(y)\) 是参数 \(N,y\) 的二项随机变量落在 \([H,B]\) 内的概率。令 \(u=\log(Ny)/\log N\)。在固定 \(u\in(2\alpha-1,1)\) 且 \(u\ne\alpha,\beta\) 时，由方差界该概率趋于 \(\mathbf1_{(\alpha,\beta)}(u)\)。故由有界收敛，
\[
 J(Q_N)^2\sim(\beta-\alpha)\log N,\qquad
 E(Q_N)\sim(\alpha^{-1}-\beta^{-1})/(N\log N).
\]
其中最左端在 \(J\) 积分下可用 \(Q_N(y)\le Ny/H\) 直接控制。对所有短向量的实线性组合，若 \(\gamma\) 有理则 \(E\) 最终为零。应用上界于残差即证。

