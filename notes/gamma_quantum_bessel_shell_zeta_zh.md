# 半段单位调和和的二阶项

取奇素数 \(p\)，\(N=p^k\)，记
\[
 S_j=\sum_{\substack{1\le u<N/2\\p\nmid u}}u^{-j},\qquad
 F_j=\sum_{\substack{1\le u<N\\p\nmid u}}u^{-j}.
\]
则
\[
 \lim_{k\to\infty}\frac{S_1+2(1-1/p)\log_p2}{N^2}
 =-\frac74 L_p(3,\mathbf 1).
\]
在 \(p=3\) 处，该极限无理，使用 [Calegari 关于小素数的定理](https://arxiv.org/pdf/math/0408214)。这里采用该文的平凡特征归一化。

## 倍乘展开

将[倍乘公式](gamma_quantum_bessel_shell_zh.md)的上半段指标换成 \(N-u\)，对数内为 \((1-N/(2u))/(1-N/u)\)。于是
\[
 S_1+2(1-1/p)\log_p2
 =-\sum_{j\ge2}\frac{2(1-2^{-j})}j N^{j-1}S_j .
\]
在除以 \(N^2\) 后，\(j\ge4\) 项之和为 \(O_p(N)\)，因 \(v_p(j)\) 至多对数增长。这里及下文 \(O_p(N^m)\) 表示赋值至少为 \(mk-O_p(1)\)。故二阶系数为
\[
 -\frac34 S_2/N-\frac7{12}S_3+O_p(N).
\]
按上下半段和奇偶分别配对，得到
\[
 F_2=2S_2+2NS_3+O_p(N^2)
 =\tfrac12 S_2+\tfrac14 NS_3+O_p(N^2).
\]
解出 \(S_3=-3F_2/N+O_p(N)\)，\(S_2/N=(7/2)F_2/N+O_p(N)\)。代回得 \(-7F_2/(8N)+O_p(N)\)。

## 归一化

为核对 \(F_2/N\) 的极限，取 \(m=(p-1)p^\ell-2>0\)。固定 \(k\) 令 \(\ell\to\infty\)，单位的 \(m\) 次幂趋于负二次幂。另一方面由 Faulhaber 公式，记 \(B_j\) 为 Bernoulli 数且 \(B_1=-1/2\)，有
\[
 \frac1N\sum_{u=0}^{N-1}u^m
 =B_m+\sum_{j=1}^m\binom mj\frac{N^j B_{m-j}}{j+1}
 =B_m+O_p(N).
\]
估计关于 \(m\) 一致，因为 von Staudt–Clausen 定理给出 \(v_p(B_i)\ge-1\)。扣除 \(p\) 的倍数时使用同一公式，乘 \(p^{m-1}\)。先令 \(\ell\to\infty\)，再令 \(k\to\infty\) 得
\[
 \lim_k F_2/N=\lim_\ell (1-p^{m-1})B_m=2L_p(3,\mathbf1),
\]
最后一步用 \(L_p(1-m,\mathbf1)=-(1-p^{m-1})B_m/m\) 和 \(m\to-2\) 在 \(p\) 进意义成立。该推导包含 \(p=3\)，无须半段倒数平方和模 \(3^k\) 为零。

## 与实端的差别

实端 \(H_{(N-1)/2}+\log(2/N)=\gamma+1/(6N^2)+O(N^{-4})\)。实端按 \(N^{-1}\) 展开，有限处按 \(N\) 展开。两端的二阶系数之差与是否假设 \(\gamma\) 有理无关，不能直接据此否定该假设。

## 在 3 处的全部系数

对 \(p=3\)，写 \(\zeta_3(s)=L_3(s,\mathbf1)\)。则
\[
 S_1+\tfrac43\log_3 2
 =-\sum_{j\ge1}(2-4^{-j})\zeta_3(2j+1)N^{2j}.
\]
为证明此式，对非负整数 \(a\) 写 \(H^*(a)=\sum_{1\le u<a,\ 3\nmid u}1/u\)。它在 \(\mathbb Z_3\) 上连续延拓，因为模 \(3^r\) 的完整单位倒数和为零。平移公式 \(H^*(x+1)-H^*(x)\) 在单位处为 \(1/x\)，其余为零。于是
\[
 H^*(N)=\tfrac12 S_1+\tfrac12(H^*(N/2)-H^*(1/2)).
\]
这是把奇数项写成 \(2i+1\) 后应用平移公式。由上面的倍乘极限，\(H^*(1/2)=-\tfrac43\log_3 2\)。

对 \(x\in3\mathbb Z_3\) 有
\[
 H^*(x)=-\sum_{j\ge1}\zeta_3(2j+1)x^{2j}.
\]
先取正整数 \(x\) 且 \(3\mid x\)。令 \(m=2\cdot3^\ell\)，对单位的 \(m-1\) 次幂求和再取极限。Faulhaber 公式中 \(x^r\) 的系数为
\[
 \frac1r\binom{m-1}{r-1}(1-3^{m-r-1}) B_{m-r},\quad 1\le r\le m .
\]
其赋值至少为 \(-2-v_3(r)\)，故可逐项取极限。奇数次系数最终为零，偶次 \(r\) 的极限为 \(-\zeta_3(1+r)\)，这里 \(3-1=2\) 保证所用的偶数都在平凡特征的插值序列内。再由连续性扩展到整个盘。合并即得公式。

[核验程序](verify_gamma_quantum_bessel_shell_zeta.py)在四个素数的 16 组有限层上核对二阶项与 \(F_2\) 的关系。
