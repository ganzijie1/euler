# 同时固定零点导数与有限处同余的有理因子

沿用[两尺度构造](gamma_split_scale_zh.md)。给定固定实数 \(\lambda\)、有限素数集 \(S\) 和常数 \(K>0\)，写 \(d=4m,\ L=\lceil Km\log m\rceil\)。可取有理函数
\[
 J(u)=\prod_\nu(1+s_\nu u)^{n_\nu}
\]
使正有理斜率的分子分母和 \(\sum |n_\nu|\) 均为 \(m^{O(1)}\)，指数为整数，且同时满足
\[
 J(u)=1+O_m(u^{d+1})\quad(u\to0),\qquad
 v_p(J(u)-1)\ge L\quad(p\in S,\ u\in\mathbb Z_{\ge0}),
\]
\[
 \log J(u)=\lambda u+o(E(u))\quad(D<u\le C^{1/3}).
\]
最后一式使用[有理对照](gamma_rational_control_zh.md)中的误差下界。常数可依赖固定参数。这里允许有些零点或极点随 \(m\) 趋近于零。

## 三组消去

取[小系数多项式与求导权重](gamma_polynomial_grids_zh.md)
\(U(X)=\sum_{i=0}^R w_i X^i,\ w_0=1,\ (1-X)^{d+1}\mid U\)。
若求导权重在零点为 \(b_0\)，将整个权重减去 \(b_0\sum_i w_i\delta_i\)，得到仅支撑在正节点上的权重 \(h_x\)。仍有
\[
 \sum h_x x^t=[t=1]\qquad(0\le t\le d).
\]
取 \(W=(R+1)^2\prod_{p\in S}p,\ y_i=1+iW\)。则
\[
 \sum_i w_i y_i^t=0\quad(0\le t\le d),\qquad
 A_0=\sum_i w_i/y_i=1+O(R/W).
\]
各 \(y_i\) 在 \(S\) 处为单位。

取正整数 \(F=m^{O(1)}\) 使 \(v_p(Fx)\ge L/m+2\) 对所有节点和 \(p\in S\) 成立。用普通最小公倍数去掉 \(S\) 中素因子得到 \(M'\)，这里最小公倍数取到 \(m^2\)。取离 \(\lambda M'/(FA_0)\) 最近的整数除以 \(M'\)，按[中国剩余定理分解](gamma_rational_control_zh.md)写成
\[
 q=\sum_P c_P/P,\qquad |FA_0q-\lambda|\le e^{-m^2/2}.
\]
其中包括 \(P=1\)，其余为 \(M'\) 的各最大素数幂。取与 \(S\) 中素数互素的整数 \(V\asymp m^H\)，再取 \(r_j=1+jV^2\)。定义
\[
 J(u)=\prod_{P,x,i,j}
 \left(1+\frac{uFxr_j}{VPy_i}\right)^{Vc_Ph_xw_iw_j}.
\]

在零点展开对数，任意 \(1\le t\le d\) 的系数都含因子 \(\sum_j w_jr_j^t=0\)。在指定素数处，所有斜率的赋值至少为 \(L/m+2\)，故更高次项的赋值至少为 \(t(L/m+2)-v_p(t)>L\)。所有因子属于 \(1+p^2\mathbb Z_p\)，所以同余成立。

在实取样区间，对 \(j=0\) 项在零点展开。由 \(h_x\) 的矩条件只剩 \(uFA_0q\) 和余项。对 \(j>0\) 项令 \(z=uFxr_j/(VPy_i)\)，写成
\[
 \log(1+z)=\log z+\log(1+1/z).
\]
第一项对 \(x,i\) 加权后为零，因为它是只依赖 \(x\) 和只依赖 \(i\) 的两项之和，两组权重总和均为零。第二项展开后前 \(d\) 阶含因子 \(\sum_i w_i y_i^t=0\)。对某个与 \(H\) 无关的固定 \(B\)，小参数 \(z\) 或 \(1/z\) 均至多 \(m^B/V\)，总绝对权重至多 \(Vm^B\)。故余项至多
\[
 2Vm^B(m^B/V)^{d+1}.
\]
选择充分大的固定 \(H\) 即得结论。

## 对无理性论证的限制

取 \(\lambda=b\gamma-a\)。将 \(R(u,1)^a\) 乘以 \(J(u)\) 后，前 \(4m\) 阶导数与指定局部同余同时保留，仍可在取样区间实现所需逼近。其代价是引入大斜率。若另要求所有斜率满足 \(s_\nu\le m^{-B'}\)，总权重有预先固定的多项式上界，且 \(B'\) 大于取样上端的增长指数，则同一 Taylor 估计直接给出 \(\log J(u)=o(1)\)。故对非零固定斜率的模拟在这一限制下不可能。该限制本身尚未提供 Gamma 乘积的算术下界。

