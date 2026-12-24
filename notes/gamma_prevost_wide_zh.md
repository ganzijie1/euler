# 宽倍率区间内的共同分母

沿用[短倍率区间](gamma_prevost_band_zh.md)记号，取 \(S\) 为全部不超过 \(P\) 的素数，\(P\to\infty\)。记 \(X=DQ,\ R=U/D\)。固定任意 \(A>0,\ 0<\epsilon<1\)，假定
\[
 R\le P^A,\qquad D\le Q^{13/2-\epsilon},\qquad
 H=\log(2+B\sum |w_d|)\le Q^{1-\epsilon}.
\]
则
\[
 \log\operatorname{den}\Big(\sum w_d A(d)\Big)\ge(1-o(1))X.
\]
下文使用 [Gafni–Tao 定理 1.2 及其后的说明](https://arxiv.org/pdf/2505.24017#page=5) 中短区间素数定理例外集的幂次节省。

## 尾和

写
\[
 W(y)=\sum_{dQ>y} w_d,\qquad T(y)=\sum_{(m,Q)=1} W(my)/m .
\]
则 \(W(y)=\sum_{(m,Q)=1}\mu(m)T(my)/m\)。固定 \(0<\delta<1\)，在 \([\delta X,X)\) 上 \(W(y)=1\)。令 \(E\) 为 \([\delta X,RX]\) 中 \(T\) 非零的集合。于是
\[
 (1-\delta)X\le\int_E\sum_{\substack{(m,Q)=1\\x/X\le m\le x/(\delta X)}}\frac1m\,dx .
\]
当 \(x\le X\) 时内和至多 1。当 \(x>X\)，只有 \(m>P\) 的项可能出现。固定小整数 \(J\)，先仅要求 \(m\) 避开前 \(J\) 个素因子。按这些素数的乘积为周期计数，在任何 \([a,a/\delta]\) 且 \(a\ge\delta P\) 上倒数和至多
\(\log(1/\delta)\prod_{p\le p_J}(1-1/p)+O_J(1/a)\)。令 \(P\) 再令 \(J\) 趋于无穷，得到一致的 \(o_\delta(1)\) 界。特别地，\(|E|\ge(1-\delta)X\)。
## 素数落入非零常值区间

取 \(2/15<\theta<1/(15/2-\epsilon)\)。由 \(\log Q\sim P\)，\(R=X^{o(1)}\)，且
\[
 D R^2 (RX)^\theta=o(X).
\]
\(T\) 在所考察区间内至多有 \(O_\delta(DR^2)\) 个跳点，因为只需 \(m\le R/\delta\) 以及 \(d\le DR\)。去掉各跳点与右端点左侧 \((RX)^\theta\) 长的部分共损失 \(o(X)\)。对其余 \(y\in E\)，区间 \([y,y+y^\theta)\) 包含于 \(E\)，端点取舍忽略零测集。

固定 \(\alpha>0\)。由上述定理，\(\theta>2/15\) 时例外集指数严格小于 1，因此在 \([\delta X,RX]\) 内除去长度 \(o(X)\) 的集合后，有 \(\sum_{y\le n<y+y^\theta}\Lambda(n)\ge (1-\alpha)y^\theta\)。将该和除以 \(y^\theta\) 后对保留的 \(y\) 积分，每个整数 \(n\) 被计入的总权重至多 \(1+o(1)\)，因为 \(y=n+O(n^\theta)\)。高次素数幂总贡献为 \(o(X)\)。于是 \(E\) 内素数对数和至少 \(((1-\delta)(1-\alpha)-o(1))X\)。

对其中每个素数 \(l\)，有 \(l^2>RX\) 且 \(l>P\)。略去整除 \(B\) 的素数后，
\[
 l\frac{\varphi(Q)}Q\sum w_d A(d)\equiv T(l)\pmod l .
\]
任一非零常值乘 \(B L_{\lfloor R/\delta\rfloor}\) 后为对数高度 \(O_\delta(H+R)\) 的非零整数。故全部约分损失至多 \(O_\delta(DR^2(H+R))=o(X)\)，包括对跳点单独处理。令 \(\alpha,\delta\) 趋零即得结论。
## 在 RH 下扩展

假设黎曼猜想。其余条件不变时，可将 \(D\) 的上界换为
\[
 R^3\log^2(2RX)=o(Q).
\]
由 [Selberg 均方估计的一种形式](https://kokunoyumeto.github.io/open-math-courses-public/courses/NT-ZETA/NT-ZETA-19.html)（定理 8.2），对 \(h\ge\log^2(2Y),\ h\le Y/2\) 有
\[
 \int_Y^{2Y}|\psi(y+h)-\psi(y)-h|^2dy\ll Yh\log^2(2Y).
\]
选 \(R\log^2(2RX)\ll h\ll Q/R^2\)，使两个不等式均为小量关系，如取两端的几何平均。跳点附近共损失 \(O_\delta(DR^2h)=o(X)\)，把区间分成二进段并用均方估计，例外集合长度至多 \(O_\alpha(RX\log^2(2RX)/h)=o(X)\)。其余推导完全相同。特别地对 \(R\le P^A\)，\(D\) 可超过 \(Q\) 的任意固定次幂。此处 RH 只用于扩大分母下界适用范围。



