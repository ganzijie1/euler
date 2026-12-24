# 在同一族奇特征内检验极限交换

沿用[权重导数](gamma_cm_dirichlethaar_zh.md)的假设。对于 \(1\le k<p/2\) 令
\[
 A_{p,k}=-\frac{\sum_{\chi\ \mathrm{odd}}\overline{\chi(k)} L(1,\chi)V_\chi}
 {\sum_{\chi\ \mathrm{odd}}\overline{\chi(k)}L(1,\chi)}.
\]
当 \(1\le k\le\log p\) 时有一致估计
\[
 A_{p,k}=\gamma+\log k+O(k^2\log p/p^2),\qquad
 \|\partial_u A_{p,k}-1\|_{L^2(du)}\ll k/\sqrt p .
\]
第一式因分母经归一化为 \((\pi/p)\cot(\pi k/p)=1/k+O(k/p^2)\)，对数导数的分子首项为 \(-\log k/k\)，余项为 \(O(k\log p/p^2)\)。第二式的余切比分子对应 \(ku^{-1}\bmod p\)，仍均匀分布。

采用 [Sondow 的无穷乘积](https://arxiv.org/abs/math/0306008) 的对数形式
\[
 \gamma=\sum_{n\ge1}\frac1{n+1}\sum_{j=0}^n(-1)^{j+1}\binom nj\log(j+1).
\]
亦可由 \(\log(j+1)=\int_0^1(1-x^j)/(-\log x)\,dx\) 直接求和，所得积分为 \(\int_0^1((1-x)^{-1}+1/\log x)\,dx\)。内和为正，逐项积分由单调收敛保证。

令 \(M=\lfloor(\log_2 p)/4\rfloor\)，构造
\[
 Z_p=A_{p,1}-\sum_{n=1}^M\frac1{n+1}\sum_{j=0}^n(-1)^{j+1}\binom nj A_{p,j+1}.
\]
这是同一个素数层上的有理仿射组合。因每个内和的系数和为零，总系数绝对值和至多 \(1+2^{M+1}\)，得到
\[
 Z_p\to0,\quad
 \|\partial_u Z_p-1\|_2\ll p^{-1/4}\log p,\quad
 \partial_{-1} Z_p=2.
\]
因此即使只允许同一层的奇特征、仅用有理数组合、不添加独立给定的常数，均方极限仍可与零值的导数不同。对这个序列取足够稀疏的素数子列，导数还几乎处处趋于 1。

## 两个频率与固定整数系数

令 \(b\to\infty,\ a=\lfloor b(1+H_b/b^2)^{b^2}\rfloor\)。这只用整数和有理运算。因 \(H_b-\log b\to\gamma\) 且 \(H_b^2/b^2\to0\)，有 \(a/b^2\to e^\gamma\)。取任意比 \(e^{3b^2}\) 大的素数 \(p_b\)。则
\[
 Z_b^*=2A_{p_b,b}-A_{p_b,a}\to0,\quad
 \|\partial_u Z_b^*-1\|_2\ll b^2/\sqrt{p_b},\quad
 \partial_{-1} Z_b^*=2.
\]
平方误差可求和，故导数几乎处处趋于 1。这里将调和数信息放进了频率选择，说明限制项数和组合系数仍允许通过改变频率破坏交换。
