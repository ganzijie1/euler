# 解析积分核的伸缩方程与共同分母

令 \(a,b\in\mathbb Z,\ b\ne0\)，取
\[
 F(t)=b(e^{-t}-(1+t)^{-1})+ate^{-t}.
\]
有 \(\int_0^\infty F(t)\,dt/t=a-b\gamma\)。例如在 \(0<\Re s<1\) 上其 Mellin 变换为
\(\Gamma(s)[b(1-\Gamma(1-s))+as]\)，在 0 处取极限即得。

设 \(\Delta_d U(t)=U(t)-U(dt)\)。考虑
\[
 F=\Delta_2U+\Delta_3V,\quad
 u_n=(-1)^n U^{(n)}(0),\quad v_n=(-1)^n V^{(n)}(0),
\]
其中 \(U,V\) 在零点解析。定义
\[
 f_n=b(1-n!)-an,\quad g_n=\gcd(2^n-1,3^n-1),\quad
 h_n=g_n/\gcd(g_n,f_n)\quad(n\ge1).
\]
以下两个结论同时成立。

* 对任意解，若 \(u_n,v_n\) 为有理数，二者的最小公分母是 \(h_n\) 的倍数。
* 若 \(a=b\gamma\)，则存在 \(U,V\in L^1(dt/t)\) 满足所有条件，并且对每个 \(n\) 同时达到最小值 \(h_n\)。

## 逐阶必要条件

按 \(n\) 阶导数比较得
\[
 (1-2^n)u_n+(1-3^n)v_n=f_n.
\]
清分母后即得。取素数 \(p>3\) 及 \(n=p-1\)。由 Fermat 小定理和 Wilson 定理，\(p\mid g_n\) 且 \(f_n\equiv 2b+a\bmod p\)。若 \(2b+a\ne0\)，除有限多个素数外，\(p\mid h_{p-1}\)。特别地对正有理候选 \(a/b\)，至 \(N\) 为止全部导数的公共分母对数至少为 \((1-o(1))N\)，由素数定理即得。此下界来自局部方程，对零点与无穷远能否同时归一化没有作出判断。

## 同时达到下界

按[两个伸缩](gamma_mellin_two_zh.md)的记号，在非零频率上改取
\[
 c_j=\frac{b(1-\Gamma(1-s_j))+as_j}{1-3^{-s_j}},\qquad c_0=0.
\]
由 Stirling 公式与同一个对数线性形式下界仍有多项式增长。由该文构造先得支于 \([1,3]\) 的分布 \(\mu_0\)。令 \(A_n=2^n-1,\ B_n=3^n-1\)。选整数 \(w_n\) 满足
\[
 B_nw_n\equiv-h_n f_n\bmod A_n.
\]
因为 \(g_n\mid h_n f_n\)，解为模 \(A_n/g_n\) 的一个剩余类。要求 \(v_n=w_n/h_n\)，可选值间距为 \(A_n/(g_n h_n)\le A_n\)。

用区间 \([1,5]\) 上的 \(P_n((x-3)/2)\) 代替原来的 Legendre 多项式。第 \(n\) 项在 \(\nu-(x\mapsto2x)_*\nu\) 的第 \(n\) 阶矩系数为
\[
 -A_n\frac{2^{2n+2}}{(2n+1){2n\choose n}}.
\]
绝对值为 \(\asymp A_n/\sqrt n\)。故选择最近的允许值所需 Legendre 系数仍为 \(O(\sqrt n)\)，得到支于 \([1,10]\) 的紧支分布。令 \(V\) 为其 Laplace 变换。于是 \(h_n v_n\) 以及 \(h_nu_n=(-h_nf_n-B_nw_n)/A_n\) 均为整数。

令 \(G=F-\Delta_3 V\)。当 \(a=b\gamma\)，所有频率同时消失。按前文取 \(U=\sum_{m\ge0}G(2^mt)=-\sum_{m\ge1}G(t/2^m)\)。前式在正无穷为 \(O(1/t)\)，后式在 \(|t|<2\) 正规收敛且在零点为零。这完成局部最小公分母与全局可积性的同时构造。

即使 \(a\ne b\gamma\)，只使用第二个级数依然得到相同的局部最小公分母及伸缩方程。此时 \(U\) 在正无穷处趋于 \((b\gamma-a)/\log2\)。因此这些局部算术条件单独不能区分两种情形。
## 超过截断阶数的素数

若 \(a,b>0\)，还有
\[
 \liminf_{N\to\infty}\frac{\log\operatorname{lcm}_{1\le n\le N} h_n}{N}\ge 5/4.
\]
取 \(N+1<p\le2N+1,\ p\equiv1,23\bmod24\)。此时 2 与 3 同为模 \(p\) 二次剩余，故 \(p\mid g_{(p-1)/2}\)。令 \(n=(p-1)/2\)，由 Wilson 定理
\[
 (n!)^2\equiv(-1)^{n+1}\pmod p.
\]
若 \(p\mid f_n\) 则 \((2b+a)^2\equiv(-1)^{n+1}4b^2\bmod p\)。两种符号均只允许有限多个素数，因 \(a,b>0\)。这两个剩余类由算术级数素数定理给出额外的 \(N/4+o(N)\) 对数贡献，与 \(p\le N+1\) 的贡献不重合。


