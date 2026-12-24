# 阈值在实零点的展开和局部系数

令 \(\eta(s)=(1-2^{1-s})\zeta(s)\)。在 \(q\downarrow0\) 时，[阈值](gamma_toeplitz_zh.md)有渐近展开
\[
 \beta_q\sim \log q+1+4\eta'(-1)+q\log(q/4)
 -4\sum_{m\ge2,\ 2\mid m}\frac{B_m\eta(m-1)}{m(m-1)}q^m.
\]
特别地，二次项为 \(-q^2\log 2/3\)。

## 常数项和正次幂

令 \({\rm FP}\) 表示在 \(s=0\) 的 Laurent 常数项。在阈值积分中乘入 \(t^s\)，利用 \(\Gamma(1+s)\zeta(1+s)\) 的常数项为零，取 \(u=t/q\) 得
\[
 \beta_q=\gamma+{\rm FP}\left[2q\Gamma(s)\zeta(s)
 -4q^{1+s}\int_0^\infty\frac{u^{s-1}}{(e^u+1)(e^{qu}-1)}\,du\right].
\]
先在 \(\Re s>1\) 计算，再延拓至 0。写 \(K(x)=1/(e^x-1)-1/x+1/2\)。分离前两项得另外两个 Mellin 项
\[
 -4q^s\Gamma(s-1)\eta(s-1)+2q^{1+s}\Gamma(s)\eta(s).
\]
由 \(\eta(-1)=1/4,\ \eta(0)=1/2,\ \zeta'(0)+\eta'(0)=-\log2\)，合并所有常数项得到精确式
\[
 \beta_q=\log q+1+4\eta'(-1)+q\log(q/4)
 -4q\int_0^\infty\frac{K(qu)}{u(e^u+1)}\,du .
\]
把 \(K\) 展开至 \(x^{2m-1}\) 后，余项在整个正半轴上为 \(O_m(x^{2m+1})\)，这是由原点附近的 Taylor 展开和远处的多项式界得到的。逐项积分得到上述渐近展开。

## 与局部式的对应

令 \(L_\infty(s)=-2\eta(s)\)。对奇正整数 \(s\) 定义
\[
 L_p(s)=\frac{1}{1-p^{-s}}\int_{\mathbb Z_p^\times}x^{-s}\,d\mu .
\]
则在实端和[局部端](gamma_toeplitz_series_zh.md)，偶数次 \(m\ge2\) 的系数都可以写为
\(2B_mL_v(m-1)/(m(m-1))\)。而对正奇整数 \(j\)，单位积分去掉因子 \(1-p^j\) 后，所得 \(\int x^j\,d\mu\) 的全环矩等于 \(-2\eta(-j)\)，由 Euler 多项式的生成函数可知。

常数项需要单独处理。扣掉 \(\log q\) 后，实端为 \(1-2L_\infty'(-1)\)。局部端为 \(1+2\int_{\mathbb Z_p}x\log_p x\,d\mu\)。若在单位群上对相应分支的 \(x^{-s}\) 在 \(-1\) 处求导，再除以固定因子 \(1-p\)，可得同样的导数表达式。其理由是 \(\log_p p=0\)，非单位项按 \(p\) 的幂给出几何级数。这里没有把 \(p^{-s}\) 当成 \(p\) 进解析函数。

欧拉常数在实端是 \(q\to\infty\) 的边界值，而上述局部收敛比较的是 \(q\to0\) 的展开。将这两个边界值直接认同还缺少依据。
