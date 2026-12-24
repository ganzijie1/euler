# 梯形公式的整数区间

采用[零阶正部分和](gamma_pade_cone_zh.md)。记 \(N=2^k\ge2\)，
\[
 U(n)=H_n-\frac1{2n},\quad a_n=U(n+1)-U(n),\quad
 l_n=\log(1+1/n).
\]
基本伸缩等式是
\[
 l_n=l_{2n}+l_{2n+1},\quad
 a_n-a_{2n}-a_{2n+1}=1/d_n,\qquad d_n=4n(n+1)(2n+1).
\]
固定整数 \(S>0\)，置 \(B=(k+1)S\)。定义
\[
 A_*=S U(2N)-B\sum_{n=N}^{2N-1}a_n,\qquad
 A=A_*+\sum_{n=N}^{2N-1}c_n/d_n .
\]
若 \(0\le c_n\le B\) 为整数，则这是允许的正部分和。起初在 \(N\le n<2N\) 取 \(W_n=B\)，在 \(2N\le n<4N\) 取 \(W_n=S\)。再对每个 \(n\) 在首段扣除 \(c_n\)，在两个子节点各加 \(c_n\)。上述对数恒等式保证
\(\sum W_n l_n=S\log(4N)\)，同时 \(S U(4N)-\sum W_n a_n=A\)。取 \(W_{4N}=S\) 并作差即还原整数权重。故一旦 \(A\) 为整数，就有
\[
 0<S\gamma-A\le S(1+2\log(4N))/(12N^2).
\]

## 有界整数表示

令 \(D_n=\operatorname{lcm}(d_N,\ldots,d_n)\)，\(T=\sum_{n=N}^{2N-1}1/d_n\)。若有理数 \(r\) 满足 \(D_{2N-1}r\in\mathbb Z\)，则可取整数 \(c_n\) 使
\[
 \sum_n c_n/d_n=r,\qquad |c_n-r/T|\le8N^2.
\]
证明设 \(\theta=r/T\)。从右向左处理 \(n>N\)，若当前余量为 \(R_n\in D_n^{-1}\mathbb Z\)，要使 \(R_n-c_n/d_n\in D_{n-1}^{-1}\mathbb Z\)，则 \(c_n\) 必须取某个模 \(m_n=d_n/\gcd(d_n,D_{n-1})\) 的剩余类。因 \(4n\mid d_{n-1},d_n\)，所以 \(m_n\le(n+1)(2n+1)<8N^2\)。

写 \(e_n=R_n-\theta\sum_{i=N}^n1/d_i\)，初始 \(e_{2N-1}=0\)。在指定剩余类内取最接近 \(\theta+d_ne_n\) 的整数，可使 \(|e_{n-1}|\le m_n/(2d_n)\)。因 \(d_n\) 递增，左右两步对 \(|c_n-\theta|\) 各至多贡献 \(4N^2\)。最后一项 \(c_N=d_NR_N\) 已是整数，同样满足要求。

## 可以保证的规模

所有 \(1,\ldots,2N\) 的倍数因子都出现在 \(N,\ldots,2N\) 中，故 \(D_{2N-1} A_*\in\mathbb Z\)。因此区间
\[
 [A_*+8N^2T,\ A_*+(B-8N^2)T]
\]
中的每个整数都可实现。由 \(d_n<64N^3\) 得 \(T>1/(64N^2)\)。故只要
\[
 S\ge80N^2/(k+1)
\]
就一定有整数解。又 \(T\sim3/(64N^2)\)，可进一步缩小常数。无理性所需的是沿无穷多个 \(N\) 取到 \(S=o(N^2/(k+1))\)，目前保证的上界仍少一个趋零因子。
