# 用整值多项式减少逐层修正量

取偶数 \(d=2s\)。沿用[逐层修正](gamma_inverse_repair_zh.md)的奇素数幂 \(P\)、\(B=(P-1)/2\) 和 \(U_i\)。改取
\[
 D=\lfloor4B/5\rfloor,\quad a=B-D,\quad l=D-2d+2\ge0 .
\]
对 \(0\le j\le l\) 取
\[
 Z_j=\Delta^D\left[\left(\frac{i(i+1)}2\right)^d
 \binom ij (U_{i+1}-U_i)\right]_{i=a}.
\]
倒数偶次矩的多项式次数至多 \(2d-3+j<D\)，质量、对数和仍为零。调和值满足
\[
 A(Z_j)=\binom{-1/2}j A(Z_0)
 =(-1)^j\frac{\binom{2j}j}{4^j} A(Z_0).
\]
因为除以 \(2i+1\) 后多项式部分次数至多 \(2d-2+j-1<D\)。

令 \(r=2l-v_2\binom{2l}l\)。利用 \(Z_l\) 与 \(Z_0\) 的整数组合可实现 \(2^{-r}A(Z_0)\)。具体地，将 \((-1)^l\binom{2l}l\) 的奇部连同符号记为 \(u\)，取 \(cu+2^r h=1\)，用 \(cZ_l+hZ_0\)。可取 \(|c|,|h|\le 4^l+1\)。二项式的 2 进赋值为 \(l\) 的二进制数位和，故 \(r=2l+O(\log(l+2))\)。

## 新的指数

与此前一样，这个调和值在 \(P\) 处提供精确的一层修正，且奇分母整除 \(\operatorname{lcm}(1,\ldots,P)\)。其绝对值至多
\[
 \frac{2^{-3d-r}}{P\binom{B-1}D}
 \le 2^d\,5^{-P/2}P^{O(1)}.
\]
用到了 \(\binom BD4^D\gg5^B/\sqrt B\)，由 Stirling 公式即得。若 \(T\ge5d+4\)，递减处理所有 \(P>T\)，每层系数不超过 \(P\)，总改变量至多
\[
 2^d 5^{-T/2} T^{O(1)}.
\]
新的估计控制调和值，未对绝对积分作同级别的断言。

对[平移差分](gamma_inverse_shift_zh.md)的 \(a_{\rm shift}=d^3\)，取 \(T=\lceil6.88d\rceil\)。由于
\[
 3.44\log5-\log2>3+\log(2\pi),
\]
修正后仍有原来的误差主项，公分母对数上界降为 \(6.88d+o(d)\)。与误差指数相比还有约 \(2.04d\) 的对数差距。

