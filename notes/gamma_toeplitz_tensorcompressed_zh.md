# 把平方倒数修正压缩成三个有理数

沿用[平方倒数修正](gamma_toeplitz_tensorsquare_zh.md)的符号，令 \(\delta=M/D^2\)。定义
\[
 C_j=\left\lfloor x^j/\delta+1/2\right\rfloor,\qquad
 y_j=x^j-C_j\delta\qquad(j=1,2).
\]
将辅助项压缩成 \(\delta,y_1,y_2\)。每一项都是 \(z_i\) 的整系数组合，内层系数至多 \(1+n^2\)，因为 \(x^j/\delta\in L^{-2}\mathbb Z\) 且 \(|y_j|\le\delta/2\)，可以使用前文的实核取整。只用素数幂与 1 已足够。

考虑整数关系
\[
 c+bx+hx^2+v\delta+s y_1+t y_2=0.
\]
凡高度 \(\le\exp(o(n))\) 的关系，必有
\[
 s=-b,\qquad t=-h,\qquad M\mid c,\qquad v=-cD^2/M-bC_1-hC_2.
\]
代入后得到关于 \(x\) 的至多二次整系数关系，清分母只需乘 \(D^2\)。所有系数的对数高度均为 \(o(n)\)，而 \(\log\operatorname{den}x\sim n\)，由有理根定理只能是零多项式。反向代入亦成立。

## 第二个极小值

在 \(c=0\) 的部分，前两个极小值等于整数平面上
\[
 \max(|b|,|h|,|bC_1+hC_2|)
\]
的前两个极小值。这两值为 \(O(1/\delta)=o(M)\)，故 \(c\ne0\) 的关系不影响它们。若 \(\gamma\) 无理，仍取固定相邻收敛分数，得到 \(\delta\lambda_2\to0\)。

若 \(\gamma=a_0/q\)，设 \(E=qC_2-a_0C_1\)。由 \(|x-\gamma|=o(\delta)\)，有 \(|E|\le(q+a_0)/2+o(1)\)。精确渐近为
\[
 \delta\lambda_2=\frac{\gamma}{q+|E|}+o(1).
\]
确实，两组独立方向至少有一组 \(l=qb+a_0h\ne0\)，而
\(q(bC_1+hC_2)=lC_1+hE\)，故代价至少 \(C_1/(q+|E|)\)。反向取短方向 \((-a_0,q)\)，再解 \(l=1\)，使 \(h\) 最接近 \(-\operatorname{sgn}(E)C_1/(q+|E|)\)，允许的剩余类内误差至多 \(q\)。此时 \(|b|\le |h|+1\)，得到所需上界。

因此三个辅助项保留了趋零判据。有理情形的归一化主项会受到舍入影响。

[228 组有理数检验](../check_gamma_tensorcompressed.py)取 \(x=a_0/q+N^{-3},\delta=1/N\)，覆盖 \(2\le q\le13\) 的所有既约真分数及四种 \(N\)。沿整数条带直接搜索第二极小值，同时检验理论下界和上述剩余类上界。样本中 \(E\) 从 \(-11\) 到 9，实测最大加性偏差为 \(104/21\)。
