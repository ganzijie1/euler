# 配对对数逼近与无理性的精度判据

对实数 \(x\) 令
\[
 B_n=\operatorname{lcm}(1,\ldots,2n),\qquad
 \rho_n(x)=\min_{\substack{c\in\mathbb Z^n\\\sum |c_j|\le nB_n}}
 \left|x-\sum_{j=1}^n c_j\log\frac{B_n+j}{B_n-j}\right|.
\]
对 \(0<x<1\) 有
\[
 \liminf_{n\to\infty}\frac{-\log\rho_n(x)}{4n^2}
 =
 \begin{cases}
 0,&x\notin\mathbb Q,\\
 1/\max_{p\mid d}p^{v_p(d)},&x=a/d,\ (a,d)=1 .
 \end{cases}
\]
约定 \(-\log0=+\infty\)。有理分支见[最大精确阶](gamma_fredholm_centered_threshold_zh.md)。

## 无理分支

只使用第一节点，步长为 \(2/B_n+O(B_n^{-3})\)，所以 \(\rho_n(x)\le 2/B_n\) 最终成立。反过来若有固定 \(\delta>0\) 使 \(\rho_n(x)\le B_n^{-1-\delta}\) 最终成立，则最小向量给出 \(r_n\in(2/B_n)\mathbb Z\)，满足
\[
 |x-r_n|\le B_n^{-1-\delta}+O(n^4/B_n^2).
\]
因 \(B_n\mid B_{n+1}\)，且 \(B_{n+1}/B_n=O(n^2)\)，有 \(r_{n+1}=r_n\) 最终成立，迫使 \(x\) 有理。因此无理数甚至满足
\[
 \liminf_{n\to\infty}\frac{-\log\rho_n(x)}{\log B_n}=1 .
\]

## 对目标常数的具体化

当 \(x=\gamma\) 时，可将目标替换为[对称乘积](gamma_fredholm_centered_zh.md)的 \(\log P_n\)，这样待比较的所有数值只含有理参数的 Gamma 值与有理数。因为两种极小值之差至多为 \(\exp(-4n^2+o(n^2))\)，而上面两种下极限均小于 1（按 \(4n^2\) 归一），所以归一化下极限相同。具体地，对任意 \(c<1\)，小于 \(\exp(-4cn^2)\) 的误差在转移时至多多出相对 \(o(1)\)，比较任意两个夹在下极限和 1 之间的指数即可。

故若能对任意 \(\eta>0\) 找到无穷多个 \(n\)，使所有允许的有理乘积 \(A_n\) 均满足
\[
 |\log(P_n/A_n)|\ge \exp(-\eta n^2),
\]
即证 \(\gamma\) 无理。有限层的非零结论尚未给出该下界。
