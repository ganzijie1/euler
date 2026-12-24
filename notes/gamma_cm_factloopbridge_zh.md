# 从归一化级数抽取实常数

对固定素数 \(p\ge5\)，取[归一化级数](gamma_cm_factloopratio_zh.md)的对数导数系数
\[
 \lambda_j=[X^j]\theta\log H_0(X)=\frac1{j/p^{v_p(j)}} .
\]
取 \(N=p^k,\ k\ge1,\ \delta=1/(p-1)\)，令
\[
 a_k=\frac p{p-1}\sum_{N/p<j\le N}\lambda_j
 =\frac p{p-1}\left(H_N-\frac1p H_{N/p}\right),\qquad
 R_k=(k+1+\delta)a_k-(k+\delta)a_{k+1}.
\]
这里 \(H_m\) 在调和数下标中表示第 \(m\) 个调和数。上式因为全部 \(p\) 的倍数贡献恰好抵消前一段完整前缀。则
\[
 R_k-\gamma\sim\frac p{12}(1-p^{-2}) k N^{-2},
 \quad v_p(R_k)\ge2k,\quad
 \log\operatorname{den}(R_k)\sim pN.
\]

实端由 Euler–Maclaurin 展开
\(a_k=\gamma+(k+\delta)\log p+p/(12N^2)+O_p(N^{-4})\) 直接得到。局部端将和改写为 \(N\) 以内与 \(p\) 互素的倒数和。将 \(j\) 换成 \(N-j\)，两倍和模 \(p^{2k}\) 等于 \(-N\sum_{p\nmid j,\ 1\le j<N}j^{-2}\)。平方倒数和模 \(p^k\) 为零，因为乘以 2 置换单位而 \(4-1\) 在该处为单位。

分母上界来自 \((p-1)^2\operatorname{lcm}(1,\ldots,pN)\)。固定 \(0<\eta<1\) 及 \(\eta pN<\ell<pN\) 中的素数，置 \(C=\lfloor pN/\ell\rfloor,\ U_b=H_b-H_{\lfloor b/p\rfloor}/p\)。对大 \(k\) 有
\[
 (1-1/p)\ell R_k\equiv
 (k+1+\delta) U_{\lfloor C/p\rfloor}-(k+\delta)U_C\pmod\ell .
\]
每个固定 \(C\) 下，右侧为斜率严格负的有理一次多项式。因这里只有有限个 \(C\)，充分大时右边非零且清固定分母后的绝对值小于 \(\ell\)。故每个这样的 \(\ell\) 都保留在最简分母中。由素数定理令 \(\eta\) 下降到 0 即得。

## 两个变量的取极限

把 \(R_k\) 代回 \(H_c(X)\) 的参数。每个固定系数在实端趋于 \(H_\gamma\) 的对应系数，局部端趋于 \(H_0\) 的对应系数。甚至模 \(p\) 二者 \(H_{R_k}\) 和 \(H_0\) 自常数项起一直到 \(p^{2k}-1\) 次相同，因为
\[
 (1-X)^{-R_k}\equiv(1-X^{p^{2k}})^{-R_k/p^{2k}}\pmod p .
\]
所以这组逼近确实涉及同一个实常数和同一局部级数，但局部极限自动抹掉了参数。即使实极限有理，这种逐项逼近也没有保证把该有理数作为局部极限。
