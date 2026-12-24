# 用各次系数的整除性把本原高度下界提高到 2/9

沿用[结式估计](gamma_gompertz_discriminant_zh.md)的记号。有
\[
 \liminf_{n\to\infty}\frac{\log H(f_n)}{n^2\log n}\ge\frac29 .
\]

## 互补子式

\(B_n\) 的每个 \(k\) 阶子式都被
\(C_1(k)=\prod_{i=0}^{k-1}(\lfloor i/2\rfloor !)^{2}\) 整除。用 \((t-1)^i\) 作为整系数幺模基变换后，第 \(i,j\) 项含有 \(\lfloor(i+j)/2\rfloor!\) 的因子，可按行和列分别提出阶乘。再用 Cauchy–Binet 回到原来的基。故 \(F_n(S+X)\) 的第 \(k\) 项被
\(C_1(k)C(n-k)\) 整除。

设 \(p\le n\) 为素数，\(d_p=v_p(D_n)\)，
\(A(x)=2(1-x)^2+x^2/2\)。由 Legendre 公式，在 \(0\le k\le n\) 上一致有
\[
 v_p([X^k]f_n(S+X))\ge
 W_p(k)-O(n\log n/\log p),\qquad
 W_p(k)=\max\left(0,\frac{n^2 A(k/n)}{p-1}-d_p\right).
\]
函数 \(W_p\) 凸，定义可延伸到全实轴。

## 排列不等式

用平移后的多项式及其导数构造结式。行指标为 \(i=0,\ldots,n-2\) 的多项式平移 \(X^if_n(S+X)\) 以及 \(i=0,\ldots,n-1\) 的 \(X^if'_n(S+X)\)。令两类行的偏移分别为 \(b=i,i-1\)，则第 \(j\) 列的系数来自原多项式的第 \(j-b\) 项。对任意非零行列式展开项，其赋值至少是相应 \(W_p(j-b)\) 之和减去 \(O(n^2\log n/\log p)\)。

把偏移和列下标同向排序时这个和最小。对两个逆序配对交换，差值总和不变而距离减小，用凸性即可。偏移排序后是 \(-1,0,0,1,1,\ldots,n-2,n-2\)，同向差值是 \(1,1,2,2,\ldots,n-1,n-1,n\)。所以
\[
 v_p(\operatorname{Res}(f_n,f_n'))\ge
 2\sum_{k=1}^{\lfloor2n/5\rfloor}
 \left(\frac{n^2 A(k/n)}{p-1}-d_p\right)-O(n^2\log n/\log p).
\]
只用前段并去掉正部符号仍是下界。

## 合并

按 \(\log p\) 加权求和，总误差 \(O(n^3)\)。由素数定理、\(\sum_{p\le n}d_p\log p\le\log D_n\) 和非零结式的高度上界得
\[
 h_n\ge\int_0^{2/5}A(x)\,dx-\frac25(1-h_n)+o(1)
 =\frac8{15}-\frac25(1-h_n)+o(1).
\]
解得 \(h_n\ge2/9-o(1)\)。
