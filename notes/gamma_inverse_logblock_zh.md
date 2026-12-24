# 连续伸缩下的一阶调和值公分母

取[奇数点公式](gamma_inverse_fourier_zh.md)的整数权重，\(b\ne0\)。记
\[
 Y_L=\sum_n w_n h_{Ln},\qquad
 D=\operatorname{lcm}_{0\le j\le r}\operatorname{den}Y_{L+j}.
\]
固定整数 \(r\ge1\) 与 \(\alpha>0\)，对整数 \(L\ge d^\alpha\) 有
\[
 \log(|b|D)\ge
 \frac{r}{r+1}d\log(L/\log d)-O_{C,r,\alpha}(d+\log L).
\]
特别地，当 \(L\) 在 \(d\) 的两个固定正幂之间，允许的连续伸缩个数趋向无穷时，下界为 \((1-o(1))d\log L\)。

## 伸缩误差

由 Binet 公式
\[
 b\gamma+b\log L-Y_L=\int_0^\infty K_w(t)\frac{2dt}{t(e^{2\pi Lt}-1)}.
\]
在 \(t\le u=\delta d/\log d\) 用[点态估计](gamma_inverse_fourier_zh.md)，将 \(t^{d+2}\) 的积分延至无穷；其余部分用绝对积分和 \(e^{-2\pi(L-1)u}\)。总计绝对值至多 \(\epsilon=(C_0\log d/L)^d\)。相减得
\[
 |b\log(1+j/L)-(Y_{L+j}-Y_L)|\le2\epsilon,\quad 1\le j\le r.
\]

## 同时逼近对数的整数线性式

取整数 \(n\ge1,\ N=r(n+1)\)。对 \(1\le j\le r,\ 0\le h\le n\)，记
\[
 c_{jh}=[y^{n-h}]\prod_{1\le i\le r,i\ne j}(j-i+y)^{-n-1},
 \qquad P_j(v)=\sum_{h=0}^n c_{jh}j^{-h}\binom{v-1}h .
\]
令
\[
 Q_j(x)=\sum_{l=0}^n(-1)^l\binom nl P_j(-l)j^{-l-1}x^l .
\]
这些多项式的全部系数共用一个 \(e^{O_r(n)}\) 以内的分母，且绝对值至多 \(e^{O_r(n)}\)。这由负二项式展开可见，涉及 \(j\) 和 \(j-i\) 的分母均为固定整数的 \(O(n)\) 次幂。

由部分分式，对整数 \(k\ge0\) 有
\[
 \sum_j\int_0^j x^k Q_j(x)dx
 =\frac{n!k!}{(k+n+1)!} T(k),\qquad T(k)=\sum_j j^k P_j(k+1).
\]
这里用 \(n!P_j(v)/\prod_{l=0}^n(v+l)\) 在 \(-l\) 处的留数。另一方面 \(T(k)\) 是 \(x^k/\prod_j(x-j)^{n+1}\) 的有限留数和，故
\[
 \sum_{k\ge0}T(k)z^k=z^{N-1}\prod_j(1-jz)^{-n-1}.
\]
在 \(L>r\) 时，展开积分分母并用 beta 积分，可得
\[
 I=\sum_{j=1}^r\int_0^j\frac{Q_j(x)}{L+x}dx
 =(-1)^{N-1}\int_0^1\frac{t^{N-1}(1-t)^n}{\prod_{j=1}^r(L+jt)^{n+1}}dt.
\]

从积分左式中作多项式除法并清分母，得到
\(I'=a_0+\sum_{j=1}^r a_j\log(1+j/L)\)，各 \(a_j\) 为整数，且绝对值至多 \(e^{c n}L^n\)。积分多项式部分只增加 \(\operatorname{lcm}(1,\ldots,n)\) 的分母。由右式上界及在 \([1/3,2/3]\) 上的下界，调整固定 \(c=c(r)\) 后有
\[
 e^{-cn}L^{-N}\le|I'|\le e^{cn}L^{-N}.
\]

## 与公分母比较

取 \(n\) 为使 \(r e^{2cn}L^{n+N}\epsilon\le1/4\) 的最大正整数。充分大的 \(d\) 下
\[
 n=\frac{d\log(L/\log d)}{(r+1)\log L+2c}+O_{C,r,\alpha}(d/\log L+1).
\]
将 \(b I'\) 中各 \(b\log(1+j/L)\) 换成相应调和值之差，误差至多 \(|I'|/2\)。新值为非零的 \(D^{-1}\mathbb Z\) 元素，且绝对值至多 \(2|b|e^{cn}L^{-N}\)。取对数即得结果。

这里检查一组连续尺度的共同代价。对单独的 \(Y_1\) 不提供下界。


