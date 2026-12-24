# Prévost 的 Legendre 矩在变动平移下的速率

用 [Marc Prévost 的恒等式](https://www-lmpa.univ-littoral.fr/publications/articles/lmpa334.pdf#page=3)。下文的 \(m\) 是单项式的次数，对应原文的 \(n-m\)。令
\[
 R_n(x)=\frac1{n!}\frac{d^n}{dx^n}(x^n(x-1)^n)=\sum_j r_{n,j} x^j,\qquad
 J_{n,m}=\int_0^1 x^m R_n(x)\left(\frac1{1-x}+\frac1{\log x}\right)dx .
\]
对 \(0\le m\le n\)，有
\[
 J_{n,m}=\gamma-2H_n+\sum_j r_{n,j}\log(m+j+1).
\]
这里 \(R_n(1)=1\)，且 \(\sum_j r_{n,j}H_{m+j}\) 在该范围内每次平移的差恰为 \(\int x^m R_n(x)dx=0\)（\(m<n\)）。

## 平移与指数

由同文的 Stieltjes 表示、正交性和分部积分，
\[
 (-1)^{n+m}J_{n,m}=
 \int_0^1\int_0^\infty
 \frac{t^m x^n(1-x)^n}{(t+x)^{n+1}}
 \frac{dt\,dx}{\log^2 t+\pi^2}.
\]
事实上将 \(x^m\) 除以 \(x+t\) 后多项式部分次数至多 \(n-1\)，余数为 \((-t)^m\)。令 \(\alpha=m/n\in(0,1)\)。指数底数为
\[
 B(x,t)=\frac{t^\alpha x(1-x)}{t+x}.
\]
先对 \(t\) 极大化得 \(t=\alpha x/(1-\alpha)\)，再得 \(x=\alpha/(1+\alpha)\)。因此
\[
 |J_{n,m}|\le \gamma e^{-n\eta(\alpha)},\qquad
 \eta(\alpha)=(1+\alpha)\log(1+\alpha)-(1-\alpha)\log(1-\alpha)-2\alpha\log\alpha .
\]
这里剩余测度总质量为 \(J_{0,0}=\gamma\)。在任意固定内部比例附近，取极大点的小邻域可知该指数渐近准确。导数为 \(\log((1-\alpha^2)/\alpha^2)\)，故最大值为 \(2\log(1+\sqrt2)\)，取在 \(1/\sqrt2\)。若按总次数 \(n+m\) 衡量，最优值为 \(\log3\)，取在 \(1/2\)。
## 相邻两阶的乘积下界

只用阶数 \(n,n+1\)。令 \(c\) 为这两阶上任意整数系数，要求全部素数的对数系数均为零。记 \(S=\sum c,\ T=\sum_m c_{n+1,m}\)，设所用位置均有 \(\eta(m/j)\ge\lambda>0\)（\(j\) 为所在阶数）。则
\[
 \left|S(\gamma-2H_n)-2T/(n+1)\right|\le\gamma e^{-\lambda n}\|c\|_1 .
\]
若两组解的投影 \((S,T),(S',T')\) 线性无关，消去 \(\gamma-2H_n\) 得
\[
 \|c\|_1\|c'\|_1\ge e^{\lambda n}/((n+1)\gamma).
\]
因而范数均小于 \(e^{\lambda n/2}/\sqrt{(n+1)\gamma}\) 的解至多给出一条投影直线。

## 单方向的充分条件

若 \(\gamma\) 有理，固定 \(1<\lambda\le 2\log(1+\sqrt2)\) 与 \(\epsilon>0\)，则所有充分大 \(n\) 下
\(\|c\|_1\le e^{(\lambda-1-\epsilon)n}\)
的解都必须有 \(S=T=0\)。事实上上述线性式的分母整除固定分母乘 \(L_{n+1}\)，故必为零。若 \(S\ne0\)，取 \(p\in[\delta n,n]\) 的素数且 \(p\nmid n+1\)。对固定 \(\delta>0\) 和充分大的 \(n\)，\(pH_n\equiv H_{\lfloor n/p\rfloor}\not\equiv0\bmod p\)，因为只涉及有限个非零有理数。故这些 \(p\) 全部整除 \(S\)，导致 \(\log|S|\ge(1-\delta+o(1))n\)，矛盾。于是 \(S=T=0\)。找到无穷多个反例可推出无理性，当前没有这类存在性证明。


