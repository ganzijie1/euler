# 余切和泰勒系数在改变 π 的尺度后何时仍收敛

取 [Bettin–Conrey 的余切和](https://arxiv.org/abs/1111.0931)及 [Akatsuka–Murakami 的公式 (1.2)–(1.4)](https://arxiv.org/pdf/2402.14216#page=2)。下文只从该泰勒系数公式出发。令 \(w\in\mathbb C^\times\)，对 \(n\ge2\) 定义
\[
 b_n(w)=\frac{B_n\zeta(n)}n w^n,\qquad
 c_n(w)=2b_n(w)+2\sum_{j=0}^{n-2}{n-1\choose j}b_{j+2}(w).
\]
于是 \(c_n(1)=g_n-1/(n(n+1))\)。由偶数点的 zeta 公式，\(c_n(w)\in\mathbb Q[(\pi w)^2]\)，这里表示对 \((\pi w)^2\) 的有理系数多项式。

## 收敛的全部尺度

普通幂级数 \(\sum_{n\ge2}c_n(w)z^n\) 有正收敛半径，当且仅当 \(w^{-1}\) 为非零整数。证明用
\[
 B_w(t)=\sum_{n\ge2}\frac{b_n(w)t^{n-1}}{(n-1)!}
 =2\sum_{\ell\ge1}\frac{d(\ell)t}{(2\pi\ell/w)^2+t^2},
\]
其中 \(d\) 是正因子数。等式来自 \(\zeta(n)^2\) 的 Dirichlet 级数，右侧在极点外局部一致收敛。系数卷积给出
\[
 \sum_{n\ge2}\frac{c_n(w)t^{n-1}}{(n-1)!}
 =2\left(B_w(t)+(e^t-1)B'_w(t)\right).
\]
在 \(t_0=2\pi i/w\) 处，\(B_w\) 有单极点。若 \(e^{t_0}\ne1\)，右侧有二阶极点，普通级数半径必为零。

反之设 \(w=1/m,\ m\) 为正整数，负号不影响系数。每个极点处 \(e^t-1=(t-t_0)+O((t-t_0)^2)\)，主部完全相消。所得整函数在半径 \(R=(2j+1)\pi m\) 上为 \(O_m((1+R)^4 e^R)\)。确实，\(\ell\le2R\) 的项用部分分式及到极点的距离下界，余项用 \(\sum d(\ell)/\ell^2<\infty\)。取 \(R=n+O_m(1)\)，Cauchy 估计和 Stirling 公式给出 \(c_n(1/m)=O_m(n^5)\)，故普通级数至少在单位圆盘内收敛。

## 端点常数

令 \(m\ge1\)，记 \(F_m(z)=\sum_{n\ge2}c_n(1/m)z^n\)。则
\[
 \lim_{z\uparrow1}\{mF_m(z)+\log(1-z)\}
 =\gamma-\log(2\pi m).
\]
写 \(B=B_{1/m}\)，\(L(a)=\int_0^\infty e^{-at}B(t)\,dt\)。在 \(a=1/z>1\) 时，逐项拉普拉斯积分后分部积分，得到
\[
 F_m(z)=2(a-1)\left(L(a-1)-L(a)\right).
\]
由双曲线计数
\(\sum_{\ell\le u}d(\ell)=u(\log u+2\gamma-1)+O(\sqrt u)\)，其中对 \(0<u<1\) 也成立。将此估计分部求和代入 \(B(t)\)，用
\(\int_0^\infty\log v\,dv/(1+v^2)=0\)，得到
\[
 B(t)=\frac{\log(t/(2\pi m))+2\gamma}{2m}+O_m(t^{-1/2}).
\]
再用 \(\int_0^\infty e^{-v}\log v\,dv=-\gamma\)，得上述极限。这也证明每个允许尺度的收敛半径恰为 1。

故在这些尺度下，令 \(Z_m\) 为相应端点常数，则 \(Z_m-Z_1=-\log m\)。即使把系数里的 \(\pi\) 从 \(\pi\) 换到 \(\pi/m\)，也没有得到 \(\gamma\) 的非平凡倍数差。将 \(\pi\) 换到一般复数时，普通级数通常已无正收敛半径。

## 不同尺度之间的有限求和

记 \(c(u/v)=-\sum_{a=1}^{v-1}(a/v)\cot(\pi ua/v)\)，其中 \(u,v\) 互素且为正。由 \(B_{1/m}(t)=m^{-1}B_1(t/m)\)，若 \(a=1/z>1,\ b=m(a-1)\)，有
\[
 F_m(z)=\frac b m\sum_{j=0}^{m-1}\frac{F_1(1/(1+b+j))}{b+j}.
\]
这是对 \(L_1(b)-L_1(b+m)\) 作望远镜求和。由文献的泰勒系数，
\[
 F_1(z)=\pi g(1-z)-\frac{1-z}{z}\log(1-z).
\]
在 \(u>0\) 有理时，余切和的周期性和奇性给出
\[
 \frac{\pi}{u}g\left(\frac{u}{u+1}\right)
 =\frac{\pi c(1/u)}u-\frac{\pi c(1/(u+1))}{u+1}
 -\frac{1}{\operatorname{den}(u)u(u+1)}.
\]
所以若 \(b>0\) 为有理数，
\[
 m F_m\left(\frac m{m+b}\right)=
 \pi c(1/b)-\frac{\pi b}{b+m}c(1/(b+m))
 -\frac m{(b+m)\operatorname{den}(b)}
 +b\log\frac{b+m}{b}.
\]

特别地，取 \(b=1\)，
\[
 mF_m(m/(m+1))=\log(m+1)-\frac{m}{m+1}-\frac{\pi}{m+1}c(1/(m+1)).
\]
右侧由有理数及代数数对数的代数线性组合构成。有限取值可由普通对数的算术理论处理。固定 \(m\) 后令 \(b\) 沿正有理数趋零时，余切和的分母随之增长，不能据有限取值的超越性断定正则化极限的算术性质。

[数值复核](../check_gamma_cotangent.py)使用 2200 位二进制精度、截到 280 次，覆盖 \(m=1,2,3\) 和 \(b=1,2/3,5/4,3/2\)。12 组截断值与有限公式的绝对差均小于 \(7\cdot10^{-27}\)。此处只核算截断值。
