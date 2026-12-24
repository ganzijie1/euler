# 非零总权重下的有理数网格

取[光滑整数构造](gamma_elliptic_smoothmass_zh.md)的 \(B,N,W,A\)，令
\[
 D=2\prod_{p\le 2m+2}p^{\lfloor\log_p N\rfloor},\qquad
 P=\prod_{2m+2<p<N}p,\qquad F=DA .
\]
对充分大的 \(m\)，在支撑 \(1,\ldots,N\) 内，总权重为 \(F\)，对数和与前 \(m\) 个平方倒数矩均为零的整数向量，可以实现
\[
 \sum c_n h_n=Y\quad\text{对每个 }Y\in P^{-1}\mathbb Z,\qquad
 \log\max|c_n|\le\max(2m\log m,\log(1+|Y|))+O(mW).
\]
这里 \(N\) 为偶数，\(N<(2m+2)^2\) 最终成立，且 \(\log D=O(m)\)，\(\log P\sim N\)。

## 逐个指定大素数处的值

初始解乘 \(D\)，其调和值的分母整除 \(P\)。依次从大到小处理 \(2m+2<p<N\)。令 \(t=(p+1)/2\)，用前文的 \(\Pi,J\) 取向量
\[
 u_p=DJ t^{2m}\left[(e_t-e_{2t})-
 \sum_{k=1}^{m+1}\Pi_k(t)(e_k-e_{2k})\right].
\]
它是整数向量，所有齐次条件成立，且高度至多 \(\exp(2m\log m+O(mW))\)。其调和值 \(U_p\) 的分母整除 \(P\)。因为 \(2t=p+1\)，唯一含 \(1/p\) 的项来自 \(H_{p+1}\)，故
\[
 p U_p\equiv-DJt^{2m}\not\equiv0\pmod p.
\]
对大于 \(p\) 的素数没有影响。添加 \(0,\ldots,p-1\) 倍 \(u_p\) 即可使当前调和值与 \(Y\) 之差在 \(p\) 处为整。遍历后差为整数，由[任意整数平移](gamma_elliptic_allshift_zh.md)补足，高度估计仍成立。

## 逼近与有理假设

任意给定实数 \(x\) 都有上述向量使
\[
 0<x-\frac1F\sum c_n h_n\le\frac1{FP}.
\]
只需取 \(Y=(\lceil FPx\rceil-1)/P\)。若 \(x\) 是固定有理数，由 \((2m+2)!\mid F\)，最终还能取 \(Y=Fx\) 达到精确相等。故即使另行证明了这个精度的单侧逼近，单凭这些代数条件仍不能区分 \(\gamma\) 与任意有理数。使用上式中的取整公式需要已知 \(x\) 的信息。
