# 远端权重不能遮蔽线性范围的巨大权重

对有限实权重 \(w\) 令
\[
 K(z)=\sum_n w_n z^2/(n^2+z^2),\quad
 A=\int_0^\infty |K(t)|\frac{2\,dt}{t(e^{2\pi t}-1)},\quad H=\sum|w_n|.
\]
设 \(R\) 为正半整数，\(m\le R/2,\ w_m\ne0\)。有
\[
 \log |w_m|\le \log A+O\left(m\log(2R/m)+\frac mR\log^+(RH/A)\right).
\]
该式不含最大下标。

## 上半圆盘

在 \(|z|<R,\ \Im z>0\) 上将 \(K\) 乘以全部 \(n<R,\ n\ne m\) 的 \((z-in)/(z+in)\)，再乘对应 \(m\) 的因子。所得全纯函数在 \(im\) 处的绝对值为
\[
 \frac{|w_m|}4\prod_{n<R,n\ne m}\frac{|n-m|}{n+m}.
\]
由[上半平面的乘积估计](gamma_inverse_poisson_zh.md)，取倒数后这一乘积的对数为 \(O(m\log(2R/m))\)。圆弧上各因子模至多为 1，且 \(|n^2+z^2|\ge|R^2-n^2|\ge R/2\)，故函数模至多 \(2RH\)。

在 \(im\) 处圆弧的调和测度为 \(4\arctan(m/R)/\pi\)，由 \((R+z)/(R-z)\) 映到第一象限可见。直径上的测度由上半平面 Poisson 测度逐集支配，这是因为在整个上半平面延拓非负边界数据后，圆弧上的值非负。合并正负半轴后的密度 \(p(t)\) 因而至多为 \(2m/(\pi(t^2+m^2))\)。

对上述全纯函数除以 \(A\) 后在 \(im\) 应用对数次调和不等式。记 \(\rho(t)=2/[t(e^{2\pi t}-1)]\)。直径贡献至多
\[
 \int_0^R p(t)\log\frac{|K(t)|\rho(t)}{A p(t)}dt+
 \int_0^R p(t)\log\frac{p(t)}{\rho(t)}dt
 \le1+2m\log(1+R^2/m^2).
\]
第一项用 \(\log x\le x\)，第二项用 \(p/\rho\le e^{2\pi t}\)。加上圆弧贡献即得结论。

## 应用

假设 \(\log H\le C d\log d\)，并且 \(m\le C d\) 处有 \(\log|w_m|\ge d\log d-O_C(d)\)。取 \(R=d\log d+O(1)\)。若 \(A<|w_m|\)，将 \(\log^+(RH/A)\) 拆成 \(\log(RH/|w_m|)+\log(|w_m|/A)\)，后一项的系数为 \(O_C(1/\log d)\)，可移项。于是
\[
 \log A\ge d\log d-O_C(d\log\log d).
\]
若 \(A\ge|w_m|\) 也成立。进一步，若 \(H\le d^de^{O_C(d)}\)，可直接取 \(R=(2C+2)d+1/2\)，此时圆弧调和测度严格小于固定的 1。用实际调和测度代替大 \(O\) 常数再移项，得到 \(A\ge d^de^{-O_C(d)}\)。

因此若一个非零的[线性区间修正](gamma_inverse_tensor_lower_zh.md)满足前 \(d\) 个倒数矩消失，且与其他权重支撑不相交，整体权重至多 \(d^de^{O_C(d)}\)，则绝对积分至少 \(d^de^{-O_C(d)}\)。这允许任意高的额外下标。若最终有向积分很小，其来源必须包括抵消。
