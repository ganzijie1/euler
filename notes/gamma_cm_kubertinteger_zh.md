# 正有理节点、整数权重与一次矩为 1

取 \(n\ge2,\ m=n-1,\ a_j=(4j+1)^2\ (0\le j\le m)\)，令
\[
 L=\operatorname{lcm}(1,\ldots,4n),\quad Q=2^{4n}L^5,
 \qquad x_j=a_j/Q,\quad c_j=\ell_j'(0).
\]
这里 \(\ell_j\) 是 \(x_j\) 的 Lagrange 基。则
\[
 c_j\in\mathbb Z,\quad \sum |c_j|\asymp Q,\quad
 0<\gamma+\sum c_j\log\Gamma(1+x_j)
 =\exp\big(-(n-1)\log Q+2n\log n+O(n)\big).
\]
特别地，所有节点严格位于同一个开单位区间，且 \(\sum c_j x_j=1\)。由最小公倍数的标准估计 \(\log Q=\Theta(n)\)。

## 整数性

在整数节点上写出导数后乘 \(Q\)，分母为
\[
 \prod_{i\ne j}(a_j-a_i)=\prod_{i\ne j}8(j-i)(2j+2i+1).
\]
其 2 进赋值至多 \(3m+v_2(j!(m-j)!)\le4m\)。对奇素数幂 \(s=p^r\le4n\)，两类线性因子合计有至多 \(2\lfloor n/s\rfloor+1\) 项为 \(s\) 的倍数，第一类已经删掉 \(i=j\)。分子在乘 \(Q\) 之前为若干带符号的 \(\prod_{i\ne j,k}a_i\) 之和，每个乘积中至少 \(2\lfloor n/s\rfloor-4\) 个线性因子被 \(s\) 整除，按重数计。逐幂相减再累加，每项的分母都由 \(Q\) 清掉。

## 大小与误差

令 \(b=1/4\)。由平方差分解，
\[
 |\ell_j(0)|=\frac{2\prod_{i=0}^m(i+b)^2}
 {(j+b)j!(m-j)!\prod_{i=0}^m(i+j+2b)}.
\]
零号系数的绝对值为 \(\prod_{i=1}^m(1-b^2/(i+b)^2)^{-1}=O(1)\)。其余系数相对于零号的比值为
\[
 \frac b{j+b}\frac{(2b)_j}{j!}
 \prod_{i=0}^{j-1}\frac{m-i}{m+1+2b+i}
 \ll (j+1)^{-3/2},
\]
其中 \((t)_j\) 是升阶乘。故 \(\sum|c_j|\ll\sum 1/x_j\ll Q\)，零号导数本身的绝对值至少 \(Q/25\)。

[误差积分](gamma_cm_kubertsquare_zh.md)给出误差 \(\asymp QA(1)/n\)，其中 \(A(1)=\prod a_j/(Q+a_j)\)。取对数并用阶乘估计即得结论。在给定节点区间上，切比雪夫下界也给出 \(\sum|c_j|\gg Q\)。

## 仍需什么

设 \(Z_n=\prod\Gamma(1+x_j)^{-c_j}\)。若 \(\gamma=a/b\) 为有理数，则
\[
 0<1-e^{-a}Z_n^b< b(\gamma-\log Z_n).
\]
因此只需给这些具体数在充分大 \(n\) 的一个无穷子列上建立 \(\exp(-o(n^2))\) 量级的下界。这里 \(a,b\) 为任意固定正整数，且只在 \(Z_n^b<e^a\) 时要求下界。整数性没有把 \(Z_n^b\) 变为有理数。固定参数的定性超越结论无法直接给出这条随 \(Q\) 变化的估计。
