# 正奇数对数矩的完备性

取 \(Z=1/2+it,\ w(t)=\pi/(2\cosh^2(\pi t))\)，令
\[
 u_j(t)=\Re(Z^j\log Z).
\]
在 \(L^2(\mathbb R,w(t)\,dt)\) 的实偶子空间中，\(u_1,u_3,u_5,\ldots\) 的实线性张成稠密。特别地，可用正奇数阶实部函数的有理线性组合在这个范数下逼近 \(u_0\)。

设实偶函数 h 垂直于全部所列函数。令
\[
 f(t)=h(t)w(t)\log Z,\qquad G(s)=e^{s/2}\widehat f(s),\qquad
 \widehat f(s)=\int_{\mathbb R} f(t)e^{ist}\,dt.
\]
由 Cauchy–Schwarz，G 在 \(|\Im s|<\pi\) 解析。因为 \(f(-t)=\overline{f(t)}\)，G 在 0 处的每个奇数阶导数恰好是 h 与相应 \(u_j\) 的内积，故 G 为偶函数。又 f 及 \(Z^3 f\) 均平方可积。由双线性 Plancherel 公式，
\[
 2\pi\int_{\mathbb R} Z^3 f(t)^2 dt
 =\int_{\mathbb R}\widehat{Z^3 f}(s)\widehat f(-s)\,ds
 =\int_{\mathbb R} G'''(s)G(-s)\,ds=0 .
\]
最后被积函数是可积奇函数。

然而
\[
 \frac{-\log Z}{\overline Z}=\int_0^\infty\frac{du}{(1+u)(Z+u)}
\]
由 \(\overline Z=1-Z\) 成立。若 \(t\ge0\)，积分的辐角在 \([-\arg Z,0]\) 内。故
\[
 \Re(Z^3\log^2 Z)=|Z|^4\Re\left(Z(-\log Z/\overline Z)^2\right)
 \ \ge\ \tfrac12 |Z|^2|\log Z|^2>0.
\]
负 t 由共轭得到。取积分的实部迫使 h 为零，证毕。

由积分泛函的连续性，[正奇数阶 J](gamma_dwork_logisticodd_zh.md) 的这些组合趋向 \(-\gamma\)。完备性陈述涉及函数范数，强于标量上的有理逼近。取极限不会自动保留有限代数独立性。
