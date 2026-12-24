# 同时趋于实欧拉常数和局部零的有理数

在[移动取值](gamma_elliptic_moving_zh.md)的端点恒等式中，\(n=(p^r-1)/2\) 时出现 \(H_{p^r-1}\)。对固定素数 \(p\ge5\) 置
\[
 A_r=\frac{p}{p-1}\left(H_{p^r-1}-\frac1p H_{p^{r-1}-1}\right),\quad
 t_r=r+\frac1{p-1},\qquad
 B_r=A_r-t_r(A_{r+1}-A_r).
\]
则
\[
 B_r-\gamma\sim\frac{p(1-p^{-2})}{12}\,r p^{-2r},
 \qquad v_p(B_r)\ge 2r+1,
 \qquad\log\operatorname{den}(B_r)\sim p^{r+1}.
\]
最后一式的证明如下。

## 两端精度

括号内的差为 \(N=p^r\) 以内所有与 \(p\) 互素的正整数的倒数和。配对 \(i,N-i\) 得该和模 \(N^2\) 等于 \(-N\sum i^{-2}/2\)。在单位群上乘 2 是置换，故逆平方和乘 \(1-1/4\) 后模 \(N\) 为零。于是 \(v_p(A_r)\ge 2r+1\)，且 \(t_r\in\mathbb Z_p\)。实端用
\[
 H_{N-1}=\log N+\gamma-1/(2N)-1/(12N^2)+O(N^{-4})
\]
得到 \(A_r=t_r\log p+\gamma+p/(12N^2)+O_p(N^{-4})\)。消去对数即得首式。

## 分母

记 \(X=p^{r+1}\)。显然分母整除 \((p-1)^2\operatorname{lcm}(1,\ldots,X)\)。下界需要处理低于 \(X/2\) 的素数。固定 \(0<\epsilon<1\)，取 \(\epsilon X<q<X\) 的素数。充分大时 \(q^2>X\)。令 \(m=\lfloor X/q\rfloor\)，则 \(qB_r\) 模 \(q\) 等于
\[
 \frac{p}{p-1}\left[(1+t_r)L(\lfloor m/p\rfloor)-t_r L(m)\right],
 \qquad L(k)=\sum_{1\le i\le k,\ p\nmid i}1/i .
\]
由于 \(m\le1/\epsilon\)，只有有限多种一次函数。每种斜率非零，因 \((\lfloor m/p\rfloor,m]\) 内必有与 \(p\) 互素的数。故对充分大的 \(r\)，所有分子均非零且绝对值为 \(O_{\epsilon,p}(r)\)，小于 \(q\)。于是这些素数全部整除分母。素数定理及 \(\epsilon\downarrow0\) 给出结论。

这给出了由同一个调和数公式产生的两个不同极限。若假设 \(\gamma\) 有理，实端误差和局部消失阶合计仍只提供 \(O_p(r)\) 的对数尺度，而分母的对数已有 \(p^{r+1}(1+o(1))\)。
