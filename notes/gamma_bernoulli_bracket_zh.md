# 两次伯努利截断之间的整数

对素数 \(p\ge31\)，令 \(b=\lfloor\log_2p\rfloor,\ n=2^b,\ s=\lfloor p/3\rfloor,\ L_p=4\operatorname{lcm}(1,\ldots,p)\)。写
\[
 R_j=(1-b)(H_n-1/(2n))+b(H_{n/2}-1/n)
   +\sum_{i=1}^j\frac{B_{2i}}{2i}\frac{1+b(4^i-1)}{n^{2i}} .
\]
则 \(\gamma\) 无理等价于无穷多个素数 \(p\) 满足 \(L_pR_{s-1},L_p R_s\) 间的闭区间没有整数。

## 余项的符号

令 \(w(t)=1/(e^{2\pi\sqrt t}-1)\)。由 Binet 公式及等比展开，
\[
 (-1)^j n^{2j}(\gamma-R_j)
 =\int_0^\infty\frac{t^j}{n^2+t}
 \big[bw(t/4)-(b-1)w(t)\big]\,dt>0.
\]
这里 \(F(v)=\gamma+\log v-H_v+1/(2v)=\int w(t)/(v^2+t)\,dt\)，对 \(F(n/2)\) 先作变量替换即可。两端点夹住 \(L_p\gamma\)，宽度为
\[
 L_p\frac{|B_{2s}|}{2s}\frac{1+b(4^s-1)}{n^{2s}}\le e^{-0.2p}
\]
对充分大 \(p\) 成立，见[两尺度余项估计](gamma_bernoulli_window_zh.md)。

若 \(\gamma\) 有理，则 \(L_p\gamma\) 最终是整数。反之若每个充分大的素数都夹有整数 \(y_p\)，则对相邻素数 \(p,p'\) 有
\[
 |y_{p'}-(L_{p'}/L_p)y_p|\le e^{-0.2p'}+(L_{p'}/L_p)e^{-0.2p}.
\]
由素数定理右端趋零，左边最终为零，故 \(y_p/L_p\) 最终等于固定有理数，其极限为 \(\gamma\)。

[纯整数检验](verify_gamma_bernoulli_bracket.py)在 \(31\le p<3000\) 的 420 个素数中，只有 \(p=31\) 的闭区间包含整数。检验只用伯努利有理系数和整数除法。它不能排除更大的素数开始连续夹住整数。
