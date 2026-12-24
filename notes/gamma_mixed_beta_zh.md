# 用两个变量的 Beta 积分调节斜率

令 \(U=m^{O(1)}\)，固定 \(\lambda\in\mathbb R\) 和 \(K>0\)。存在形如
\[
 G(u)=\prod_\nu
 \left(\frac{\Gamma(1+r_\nu u+s_\nu)}
 {\Gamma(1+r_\nu u)\Gamma(1+s_\nu)}\right)^{n_\nu}
\]
的有限乘积，在 \(0\le u\le U\) 一致满足
\[
 |\log G(u)-\lambda u|\le e^{-Km\log m}.
\]
这里 \(r_\nu,s_\nu\) 是正有理数，分子分母和整数指数绝对值总和均可控制在多项式规模内。所有参数 \(r_\nu U+s_\nu\) 可小于预先指定的 \(m^{-B}\)。每一项的带符号参数增量和恒为零。

取[整数求导权重](gamma_polynomial_grids_zh.md) \(b_x\)，精确到次数 \(4m\)。置
\[
 f(v,w)=\log\Gamma(1+v+w)-\log\Gamma(1+v)-\log\Gamma(1+w).
\]
在原点 \(\partial_v\partial_w f=\zeta(2)\)。记 \(D\) 为求导权重绝对值和与节点复杂度的多项式上界。令 \(V=m^H\)，对整数 \(P\ge1\) 令
\[
 g_P(u)=V^2\sum_{x,y} b_x b_y f(ux/(VP),y/V).
\]
零节点的项为零。由两个独立的求导公式，
\[
 g_P(u)=\frac{u\zeta(2)}P+
 O\left(V^2D^2((U+1)D/V)^{4m+1}\right).
\]
令 \(M=\operatorname{lcm}(1,\ldots,m^2)\)。将离 \(\lambda M/\zeta(2)\) 最近的整数除以 \(M\)，按[中国剩余定理](gamma_rational_control_zh.md)写成 \(q=\sum c_P/P\)，包括 \(P=1\)。则 \(\sum|c_P|\) 是多项式大小。取 \(\log G=\sum c_Pg_P\)，因 \(\log M\sim m^2\)，取固定 \(H\) 足够大即得到结论。

## 边界条件的重要性

取 \(\lambda=-\gamma\) 就可把[两尺度乘积](gamma_split_scale_zh.md)的对数降到 \(E(u)+o(E(u))\)，无需任何有理性假设。此选择使用了 \(\gamma/\zeta(2)\) 的高精度近似。若只使用 \(-a/(b\zeta(2))\) 的近似，则主项是 \((\gamma-a/b)u\)，问题仍在。

这些因子引入了不随 \(u\) 缩放的位移 \(s_\nu\)。若将位移也同时乘以 \(u\)，混合项变为二次，零点对数导数恒为零，无法直接作相同调节。因此同时缩放所有增量是原构造中值得保留的条件。

