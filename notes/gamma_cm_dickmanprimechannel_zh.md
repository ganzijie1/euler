# 自对偶有限乘积在极点附近的缩放

令 \(X\ge2,L=\log X,d_p=\lfloor L/\log p\rfloor\)。取[非负对数系数持续到最高阶的因子](gamma_cm_dickmanprimeclass_zh.md)
\[
 F_{p,d}(T)=(1-T)\sum_{j=0}^{d-1}p^jT^{2j}+p^dT^{2d},
 \qquad Z_X(s)=\zeta(s)\prod_{p\le X}F_{p,d_p}(p^{-s}).
\]
在 1 处的留数为 1，Laurent 常数精确等于
\[
 C_X=\gamma-\sum_{n\le X}\frac{\Lambda(n)}n,
\]
因为 \(F'_{p,d}(1/p)/p=(1-p^{-d})/(p-1)\)。这里 \(\Lambda\) 为 von Mangoldt 函数。

令 \(\operatorname{Ein}(z)=\int_0^z(1-e^{-t})dt/t\)，\(f(z)=ze^{-\operatorname{Ein}(z)}\)。对固定紧集上的复 w 和任意固定 A，有
\[
 \frac{w}{L}Z_X(1+w/L)
 =\frac{f(2w)}{2f(w)}
 \left(\frac{2w}{L}\zeta(1+2w/L)\right)+O_A(L^{-A}).
\]
所有可去点均取延拓值。特别地括号的展开是 \(1+2\gamma w/L+O(L^{-2})\)。因此 \(C_X=-L+2\gamma+O_A(L^{-A})\)。

## 局部截断

写 \(s=w/L\)，将每个有限因子换为
\((1-p^{-1-s})/(1-p^{-1-2s})\)。相对误差为
\[
 p^{-d(1+2s)}\frac{p^{-1-s}-p^{-1-2s}}{1-p^{-1-s}}.
\]
其总绝对值为 \(O(X^{-1/2})\)，因为 \(p^{d+1}>X\)，对 \(p\le\sqrt X\) 逐项用 \(O(1/X)\)，其余用 \(O(1/p^2)\)。取对数并把素数幂限制到 \(p^j\le X\)，总误差仍为 \(O(X^{-1/2})\)，由同样界及几何尾和可得。所得主项为
\[
 \sum_{n\le X}\frac{\Lambda(n)}n h_s(\log n),\qquad
 h_s(v)=(e^{-2sv}-e^{-sv})/v.
\]

## 分离连续项

用[带误差的素数定理](https://kskedlaya.org/18.785/errorbounds.pdf)及分部求和，
\[
 E(v)=\sum_{n\le e^v}\Lambda(n)/n-v
 =-\gamma+O((1+v)^2e^{-c\sqrt v}).
\]
极限常数来自在实数 \(a\downarrow0\) 时比较
\(-\zeta'(1+a)/\zeta(1+a)-1/a\) 的极限。连续项
\(\int_0^L h_s(v)dv=\operatorname{Ein}(w)-\operatorname{Ein}(2w)\)。
其余为 \(\int_0^L h_s\,dE\)。对 \(h_s\) 按 s 展开到任意固定阶，利用 E 的尾界分部积分，逐项把多项式矩上限延至无穷，误差小于任何固定负幂。截断到 B 阶时余项在 \(v\le L\) 上为 \(O_B(|s|^{B+1}v^B)\)，对 v 求导后为 \(O_B(|s|^{B+1}v^{B-1})\)，分部积分时用 \(E+\gamma\) 即给出 \(O_B(L^{-B-1})\)。

为识别这些矩，取实数 \(s>0\) 时直接计算
\[
 \int_0^\infty h_s(v)\,dE(v)=
 \log(2s\zeta(1+2s))-\log(s\zeta(1+s)).
\]
在零点的右侧逐阶求导可由上述衰减界保证。右边在零点解析。于是任意固定阶均取自同一解析函数，指数化即得断言。
