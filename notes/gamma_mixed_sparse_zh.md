# 稀疏整数节点的正核下界与莫比乌斯反演

沿用[同号核](gamma_mixed_general_zh.md)的记号，现允许节点为任意不同正整数 \(n_i\le M\)，共 \(r\) 个。权 \(b_i=a_i/D\) 有理，\(\sum b_i=1,\ \sum b_i\log n_i=0\)，且
\[
 J(t)=\sum_{i=1}^r b_i/(t+n_i^2)\ge0\quad(t>0).
\]
令 \(R=\sum b_i g_{n_i}\)。以下推导待复核。

## 仅使用正性的下界

由正轴积分，在 \(r^2\le t\le 2r^2\) 上把分子首一多项式缩放到长度为 1 的区间，与 \(r-1\) 阶移位 Legendre 多项式配对，得到
\[
 \gamma-R\ge
 \frac{e^{-2\pi\sqrt2\,r}}{(2r-1)\binom{2r-2}{r-1}}
 \left(\frac{r^2}{M^2+2r^2}\right)^r .
\]
只要 \(r=o(M)\)，就有 \(\log(\gamma-R)\ge-o(M)\)。这里没有使用分母条件。

## 大素数支集

再假设某固定 \(0<c<1\) 满足 \(cM\le n_i\le M\)，且
\[
 r\le\exp(o(\sqrt{\log M})),\qquad
 r\log(2+D+\sum|a_i|)=o(M).
\]
则对每个固定 \(0<\delta<c\)，有
\[
 \liminf \frac{\log\operatorname{den}R}{M}
 \ge\frac{c-\delta}{\sum_{k\le1/\delta}|\mu(k)|/k}>0.
\]
因此 \(\operatorname{den}(R)(\gamma-R)\to\infty\)。

定义
\[
 B(x)=\sum_{n_i\ge Mx} b_i,\qquad
 A(x)=\sum_i b_iH_{\lfloor n_i/(Mx)\rfloor}
     =\sum_{k\le1/x}B(kx)/k .
\]
由有限莫比乌斯反演有 \(B(x)=\sum_{k\le1/x}\mu(k)A(kx)/k\)。在 \([\delta,c]\) 上 \(B=1\)。令 \(S=\{x\in[\delta,1]: A(x)\ne0\}\)。每个 \(x\in[\delta,c]\) 必有一项 \(\mu(k)A(kx)\ne0\)，故
\(c-\delta\le |S|\sum_{k\le1/\delta}|\mu(k)|/k\)。

在 \([\delta,1]\) 上 \(A\) 只有 \(O_\delta(r)\) 段。由[第一切比雪夫函数的误差估计](https://arxiv.org/abs/2211.00840)，\(p/M\in S\) 的素数对数和为 \(M|S|+o_\delta(M)\)。每段上 \(D\operatorname{lcm}(1,\ldots,\lfloor1/\delta\rfloor)A\) 为整数，所有非零段的这些整数的对数绝对值之和为 \(o_\delta(M)\)。除去其素因子，\(pDR\equiv DA(p/M)\not\equiv0\bmod p\)，故 \(p\) 在 \(R\) 的既约分母内，得到下界。

## 有限次变号时的多个矩

去掉 \(J\ge0\)，保留质量为 1。设 \(s\) 是正轴上的变号次数，
\[
 I_j=\int_0^\infty t^j J(t)\frac{dt}{e^{2\pi\sqrt t}-1}.
\]
则存在绝对常数 \(C>0\)，使
\[
 \max_{0\le j\le s}r^{-2j}|I_j|
 \ge e^{-Cr}\left(\frac{r^2}{M^2+2r^2}\right)^r.
\]
证明如下。把变号点写成 \(r^2\alpha_i\)，用
\(U(x)=\prod_{i=1}^s(x-\alpha_i)/(1+\alpha_i)\) 乘在积分核上。它的系数绝对值之和是 1，且 \(U(t/r^2)J(t)\ge0\)，因为无穷远处二者均为正。将 \(J\) 的分子写成 \(r^{2(r-1)}V(t/r^2)\)，其中 \(V\) 为首一 \(r-1\) 次多项式。在 \(1\le x\le2\) 上有
\[
 \int_1^2 |V(x)U(x)|\,dx\ge e^{-C_0 r}.
\]
事实上，对任意复数 \(z\)，\(\int_1^2\log|x-z|\,dx\ge-1-\log 2\)，先投影到实部，再取区间中点即得。对 \(U\) 的因子，当 \(\alpha_i\le4\) 时仅多损失 \(\log5\)，大于 4 时比值绝对值大于 \(2/5\)。将各对数相加后用 Jensen 不等式。限制积分在 \(r^2\le t\le2r^2\)，得到所述结果。

## 同时消去对数的代价

把 \(t^j\) 除以 \(t+n_i^2\)，商的各项与密度积分都是有理数，因为
\(\int_0^\infty t^{l-1}/(e^{2\pi\sqrt t}-1)\,dt=|B_{2l}|/(2l)\)。
因此
\[
 I_j\in \mathbb Q+\gamma\sum_i b_i(-n_i^2)^j+
 \sum_i b_i(-n_i^2)^j\log n_i.
\]
若对 \(0\le j\le s\) 的素数对数项均要求逐项消去，则任一出现的素数至少要在 \(s+2\) 个非零权节点中出现。否则对该素数 \(p\) 考察
\(\sum_i b_i v_p(n_i)n_i^{2j}=0\)，取前若干行得到可逆的 Vandermonde 矩阵，推出所有相关权为零。此处只用素数对数在有理数上的线性独立性。

因而在上述分母增长条件下，用同一公分母清掉这些线性式的有理系数时，若同时消去了全部对数，则至少一个整数线性式的绝对值指数增长。这里用到第零个线性式的有理项是 \(-R\)。这仍允许单独一个带符号积分非常小。
