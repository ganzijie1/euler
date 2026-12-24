# 无穷缩放误差的两种符号和准确的对数上极限

记 \(e_n=\gamma-Z_n\)，其中 \(Z_n\) 为[无穷缩放有理和](gamma_moment_infinite_zh.md)。对任意满足
\(\#(E\cap[N,2N])=O(N^\alpha)\) 的集合 \(E\)，其中固定 \(0\le\alpha<1/2\)，以及任意符号 \(\sigma=\pm1\)，有
\[
 \limsup_{\substack{n\to\infty,\ n\notin E\\\sigma e_n>0}}
 \frac{\log|e_n|}{(\log\log n)^2}=-\frac1{\log 2}.
\]
两个符号均出现无穷多次。尤其可剔除[三进分母估计](gamma_moment_infinite_three_zh.md)中的例外。

## 带符号的 Mellin 矩

令 \(G(w)=\sum_{i\ge0} b_i\Phi(w/2^i)\)，沿用前文的 \(R(z)=\sum b_i z^i\)。分部积分表明 \(G\) 在正无穷快于任何幂次衰减，故其 Mellin 变换在 \(\Re s>0\) 全纯。在 \(0<\Re s<2\) 时绝对收敛给出
\[
 M_G(s)=R(2^s)M_\Phi(s).
\]
将 \(\Phi(w)\) 在无穷远展开至任意固定阶，逐项减去 \(w^{-2r}\) 尾项，右边即给出亚纯延拓。具体地 \(M_\Phi\) 在 \(2r,\ r\ge1\) 的留数为
\(-A_r,\ A_r=(-1)^r g^{(2r-1)}(0)\)。由[导数公式](gamma_moment_scales_zh.md)，\(A_r>0\) 对充分大的 \(r\) 成立，且 \(\log A_r=r\log r+O(r)\)。

由乘积求导，
\[
 M_G(2r)=-A_r(\log2)\,4^r R'(4^r)
 =(-1)^{r+1}A_r(\log2)\,4^{r(r-1)/2}
 \prod_{k=1}^{r-1}(1-4^{-k}).
\]
所以正负矩轮流出现，绝对值的对数为 \((\log 2)r^2+r\log r+O(r)\)。

## 返回离散误差

取 \(x=\tanh^2 w,\ c_n=\binom{2n}n/4^n\)。则
\[
 G(w)=\operatorname{sech} w\sum_{n\ge0}c_ne_n\tanh^{2n}w .
\]
权重为正且和为 1。例外集合上的 \(c_n\) 可求和，故它对右边贡献 \(O(e^{-w})\)。对 \(n<e^w\) 的部分用 \(c_n=O((n+1)^{-1/2})\) 得 \(O(e^{-w/2})\)。

假定某一符号的上极限严格小于所述数值，或该符号只有有限个下标。则有 \(D>1/\log2\) 使
\[
 \sigma G(w)\le O(e^{-w/2})+\exp(-D(\log w)^2)
\]
对充分大 \(w\) 成立。乘 \(w^{2r-1}\) 积分，右边连同有界区间贡献至多
\(\exp(O(r\log r))+O_D(\exp(r^2/D))\)。这与使 \(\sigma M_G(2r)>0\) 的无穷多阶矩矛盾。配合已有上界即证。
