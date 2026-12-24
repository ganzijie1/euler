# 树函数与 Charlier 误差的生成函数

令 \(f_n=n^n/n!\)，取 \(T=xe^T,\ Y=xe^Y(1-Y)\) 在零点消失的解。对 \(0<x<1/e\)，有
\[
 G(x)=\sum_{n\ge1} f_n(A_n-H_n)x^n
 =-\frac{\log T}{1-T}-\int_0^Y\frac{dt}{xe^t-t}.
\]
这里 \(A_n\) 来自[离散展开](gamma_charlier_zh.md)。

## 推导

令 \(t_u=xe^{t_u}(1-ut_u)\)，\(C_u=x\partial_x\log t_u\)。Lagrange 反演给出
\[
 C_u=\sum_{n\ge0} x^n [z^n]e^{nz}(1-uz)^n,\quad C_0=1/(1-T).
\]
故由[单和公式](gamma_charlier_window_zh.md)
\[
 G=\int_0^1\frac{C_0(x)-C_0(xv)}{1-v}dv+
 \int_0^1\frac{C_u-C_0}{u}du.
\]
先对小正 \(x\) 展开。第一式用 \(t=T(xv)\)，第二式用 \(t=t_u\)，此时 \(C_u\,du/u=-dt/(xe^t-t)\)。将第一积分截到 \(v=t_\epsilon e^{-t_\epsilon}/x\)，第二积分自 \(\epsilon\) 开始，则和为
\[
 -\frac{\log t_\epsilon}{1-T}-\int_0^Y\frac{dt}{xe^t-t}.
\]
这是因为 \(1-t_\epsilon e^{-t_\epsilon}/x=\epsilon t_\epsilon\)。取极限即可。对所述正实区间有 \(0<Y<T<1\)，从而可沿该段延拓。

## 误差本身

定义
\[
 J(x)=\int_0^\infty\left(\frac1{s+xe^{-s}}-\frac1{s+1}\right)ds.
\]
则
\[
 \sum_{n\ge1} f_n E_n x^n
 =J(x)-\int_0^Y\frac{dt}{xe^t-t}.
\]
下面给出有限部计算。置 \(v=s e^s,\ h(v)=1/(1+s)\)，于是 \(h(v)=\sum_{n\ge0}(-1)^n f_n v^n\)，其中 \(f_0=1\)。第一项换元后为 \(h(v)dv/(v+x)\)。对 \(0<x<R<1/e\)，在 \([0,R]\) 展开 \(h\) 并对 \(v^j/(v+x)\) 作多项式除法，在 \([R,\infty)\) 展开分母（常数项保留原减项）。于是 \(J(x)+h(-x)\log x\) 在零点解析，\(n\ge1\) 的系数为
\[
 (-1)^n\operatorname{FP}\int_0^\infty h(v)v^{-n-1}dv .
\]
有限部按 \(v\) 截断后舍弃负幂和对数项。常数项为零，因 \(J(x)+\log x=\int_0^\infty ((s+xe^{-s})^{-1}-(s+x)^{-1})ds\to0\)。

对 \(\Re u<0\)，在原点逐项减去有限阶 Taylor 多项式并作解析正则化，得
\[
 \operatorname{reg}\int_0^\infty h(v)v^{u-1}dv=\Gamma(u)(-u)^{-u}.
\]
为验证换元，先取非整数负实 \(u\)，令 \(v=s e^s\)，积分变为 \(s^{u-1}e^{us}ds\)。因截断产生的负幂均非整数，重参数化不改变常数项。右侧由固定正衰减参数的 Gamma 积分作解析延拓得到。最后用亚纯延拓在 \(-n\) 处取 Laurent 常数项，得
\[
 (-1)^n f_n (H_n-\gamma-\log n-1).
\]
故 \(J(x)=-\log T/(1-T)-\sum_{n\ge1}f_n(\gamma+\log n-H_n)x^n\)，用到 \(T=x e^T\)。与前式相减即得。
