# 混合矩在负整数的有限部分和一次式的根

用[消去多项式](gamma_mixed_jet_zh.md)令
\[
 I_n=\int_0^\infty x^{-n-1}c_{n+1,\gamma}(x)\,dx,\quad
 C=(\gamma^2+3\zeta(2))/2,\quad a_i=1/i!^2.
\]
以下计算待复核。记 \(H_n^{(2)}=\sum_{j=1}^n j^{-2}\)，则
\[
 I_n=a_n(C+2H_n^2+H_n^{(2)}-2\gamma H_n)
 +\sum_{i+j=n,\ j>0}\frac{a_i}{j\,j!}(2H_i-\gamma-1/j).
\]

## 展开

在 \(\Re s>0\) 上，\(c_{n+1,\gamma}\) 的 Mellin 变换为
\[
 \Gamma(s)^2+\sum_{j=0}^n
 [p_j\Gamma'(s+j)+(2\gamma p_j-2q_j)\Gamma(s+j)].
\]
由零点消去，原积分在 \(\Re s>-n-1\) 解析。取 \(s=-n\) 的常数项，使用
\[
 \Gamma(-k+t)=\frac{(-1)^k}{k!}
 \left(\frac1t+H_k-\gamma+
 \frac{(H_k-\gamma)^2+\zeta(2)+H_k^{(2)}}2t+O(t^2)\right).
\]
化简用 \(S_d(z)=\sum_{j\ge1}z^j/(j^d j!)\) 以及
\[
 \sum_{k\ge0}\frac{(-z)^k}{k!}H_k=-e^{-z}S_1(z),\quad
 \sum_{k\ge0}\frac{(-z)^k}{k!}\frac{H_k^2+H_k^{(2)}}2=-e^{-z}S_2(z).
\]
两式都可由求导加上原式检查。乘以 \(e^zA,e^zB\) 并取第 \(n\) 个系数便得结果。

## 消去二次常数

\(I_0=C\)。写 \(I_n-a_nI_0=X_n-\gamma Y_n\)，则
\[
 Y_n=2a_nH_n+\sum_{i+j=n,\ j>0}a_i/(j\,j!).
\]
虽然 \(Y_n>0\) 且 \(I_n\to0\)，但
\[
 X_n/Y_n=\log n+2\gamma+o(1).
\]
确实，对权重 \(w_i=a_i/((n-i)(n-i)!)\)，相邻比为
\((n-i)^2/((n-i-1)(i+1)^2)\)。
任取固定 \(0<\delta<1/2\)，在 \(i\le(1-\delta/2)\sqrt n\) 时该比一致大于 \(1+c_\delta\)，在 \(i\ge(1+\delta/2)\sqrt n\) 时一致小于 \(1-c_\delta\)（在比值存在的范围内）。因此 \(|i/\sqrt n-1|>\delta\) 的相对质量指数小于 \(O_\delta(e^{-c'_\delta\sqrt n})\)。单独的 \(a_n\) 项比 \(w_0\) 还小 \(n/n!\) 倍。集中区内 \(2H_i-1/(n-i)=\log n+2\gamma+O(\delta)+o(1)\)，令 \(\delta\) 趋零即可。原积分趋零也可用 \(\sum w_i\le e^{2\sqrt n}/n!\) 得到。

所以此处的有理根直接发散。若要从根中恢复 \(\gamma\)，还要减去增长的对数项。

## 扣去调和数项

取 \(W_{n,j}=\binom nj^2 j!\)，并定义
\[
 Z_n=(n!)^2(X_n-\gamma Y_n)-\sum_{j=1}^n W_{n,j}H_j/j,
 \qquad
 F_n=\sum_{j=0}^n W_{n,j}(2H_{n-j}-H_j-\gamma).
\]
则 \(Z_0=0\)，且
\[
 Z_n-Z_{n-1}=2F_n/n-F_{n-1}-1/n^2.
\]
验证时将 \(Z_{n-1}\) 中的权乘 \(n^2\) 换成 \(W_{n,j}(n-j)^2\)，并用 \(H_{n-1-j}=H_{n-j}-1/(n-j)\)。其中 \(j=0\) 的单独项给出
\(n^2[(2H_n^2+H_n^{(2)}-2\gamma H_n)-(2H_{n-1}^2+H_{n-1}^{(2)}-2\gamma H_{n-1})]=2n(2H_n-\gamma)-1\)。
对剩余项可用[移位公式](gamma_ein_integral_high_zh.md) \(F_n(t)=n^2F_{n-1}+1\) 收尾。[有理数核验](check_gamma_mixed_negative.py)分别检查常数项与一次项至第 128 阶。

由 [Hessami Pilehrood 两位作者的定理 1](https://arxiv.org/pdf/1010.1420#page=11)，
\(F_n\sim\sqrt{\pi/e}\,n!\exp(-2\sqrt n)n^{-1/4}\)。
因此 \(F_{n-1}\sim F_n/n\)，得 \(Z_n-Z_{n-1}\sim F_n/n\)。这个增量的前一项与后一项之比趋零，故 \(Z_n\sim F_n/n\)。同样递推在 \(-\gamma\) 的系数上给出 \((n!)^2Y_n\sim\sum_j W_{n,j}/n\)，其中求和覆盖全部 \(j\)，可用前述集中性直接看出。修正后有理根收敛到 \(\gamma\)，但线性式本身仍趋向正无穷。

## 修正以后约分也不够

写 \(Z_n=A_n-\gamma B_n\)，记 \(d_n\) 为 \(A_n/B_n\) 的既约分母。则
\[
 \log d_n\ge\log\operatorname{lcm}(1,\ldots,n)-O(n^{2/3}\log n).
\]
事实上对任何素数 \(p\le n\)，取最大 \(p^a\le n\) 以及 \(k=\lfloor n/p^a\rfloor\)。因为 \(W_{n,j}/j\) 在 \(j\ge1\) 时为整数，直接由有限和得
\[
 p^{2a} A_n\equiv 2H_k^2+H_k^{(2)},\qquad
 p^a B_n\equiv2H_k \pmod p .
\]
在第一式右边非零时，\(p^a\mid d_n\)。若两式均非零，\(v_p(d_n)=a\)。

舍去 \(p\le n^{2/3}\) 至多损失 \(n^{2/3}\log n\)。余下 \(a=1,\ k\le n^{1/3}\)。每个例外素数都整除某个正整数 \((k!)^2(2H_k^2+H_k^{(2)})\)，这些整数的对数之和为 \(O(n^{2/3}\log n)\)，即得下界。上述检验程序还对每个 \(n\le128\) 检查了所有这些局部断言。

由素数定理和已有的 \(F_n,\sum W_{n,j}\) 渐近式，
\[
 \log\left(d_n\left|A_n/B_n-\gamma\right|\right)
 \ge n-o(n)-4\sqrt n+O(1)\longrightarrow+\infty .
\]
故这列逼近即使完全约分，也不能直接给出绝对值趋零的整数线性式。
