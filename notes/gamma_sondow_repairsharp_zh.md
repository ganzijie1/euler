# 修正任意有理余数的线性高度是最优的

固定常数 \(C\ge1\)。对充分大的 \(J\)，存在 \(z\in(0,J^{-5}]\)，分母整除 \(D=\operatorname{lcm}(1,\ldots,18J)\)，使得
\[
 \sum_{1\le j\le CJ} b_j(6H_j-1/(j(j+1)))\equiv z\bmod1,\qquad b_j\in\mathbb Z
 \quad\Longrightarrow\quad
 \max |b_j|\gg_C J.
\]
因而[一次修正](gamma_sondow_linearrepair_zh.md)在最坏情形下达到最优数量级。这里甚至允许任意权重和与任意乘积。

## 大素数处的局部量

取 \(L=\lceil C\rceil+2,\ M=\operatorname{lcm}(1,\ldots,L)\)。在 \([J,3J]\) 中取素数 \(p<q\) 且 \(q-p=O(1)\)。这一输入可用 [Maynard 的 Small gaps between primes，第 4 节](https://arxiv.org/pdf/1311.4600#page=5)，其中命题 4.2 的证明对固定合适的可容许元组在每个充分大的 \(N\le n<2N\) 上给出正的加权和，取 \(N=J\) 即可。

记 \(R\) 为上式左侧有理数，\(H=\max |b_j|\)。下标外补零。令
\[
 F(x)=\sum_{k=1}^L\frac M k\left(6\sum_{j\ge kx}b_j-b_{kx}+b_{kx-1}\right).
\]
对 \(x=p,q\)，有 \(MxR\equiv F(x)\bmod x\)。原因是所有分母都小于 \(x^2\)，且 \(1/(j(j+1))=1/j-1/(j+1)\)。显然
\[
 |F(x)|\ll_C JH,\qquad |F(q)-F(p)|\ll_C(q-p)H .
\]
因此取到圆群，得到
\[
 \left\|\frac{[Mqz]_q}q-\frac{[Mpz]_p}p\right\|
 \le\left|\frac{F(q)}q-\frac{F(p)}p\right|
 \ll_C (q-p)H/J .
\]
其中 \([\,]_x\) 表示在分母与 \(x\) 互素时先模 \(x\) 再取标准代表。

## 选择目标

令 \(z=a/D\)。因为 \(p,q\) 在 \(D\) 中的指数均为一，且与 \(M\) 互素，可由中国剩余定理选择 \(1\le a\le pq\) 使 \([Mpz]_p=0,\ [Mqz]_q=(q-1)/2\)。由 \(D\) 的指数增长，最终 \(z\le J^{-5}\)。上式左侧大于 \(1/3\)，给出结论。

对原无理性问题，目标余数为零，两个局部量同时为零。这个下界限制了任意余数修正的通用方法，仍允许为特定余数寻找更小的系数。
