# 有限傅里叶反演给出的精确范数

沿用[有限层插值](gamma_lambert_finite_zh.md)的 \(N=p^h\)，令 \(X=1+T\)，写
\[
 C_h(T)=\sum_{0\le j<N}X^j\left(A_j+(X^N-1)B_j\right).
\]
则 \(p\nmid j\) 时 \(A_j=B_j=0\)，而 \(p\mid j\) 时
\[
 A_j=p/N,\qquad B_j=\frac pN b_j,\qquad b_j\in\mathbb Z_p.
\]
从而 \(\|C_h\|_1=p^{h-1}\)，比前文上界更强。

## 反演

设 \(S_j=\{1\le a<N:p\nmid a,\ \log_p a\equiv j\bmod N\}\)。在模 \(N\) 的单位中，局部对数的像为 \(p\mathbb Z_p/N\mathbb Z_p\)，每个非空纤维有 \(p-1\) 个元素。由单位平均定义和有限傅里叶反演，
\[
 A_j=\frac p{(p-1)N}|S_j|,\qquad
 j A_j+NB_j=\frac p{(p-1)N}\sum_{a\in S_j}
 \int_{\mathbb Z_p}\log_p(a+Nt)\,dt .
\]
积分表示 Volkenborn 平均。对 \(p\mid j\) 得
\[
 b_j=\frac1{p-1}\sum_{a\in S_j}
 \left(\frac{\log_p a-j}N+
 \sum_{l\ge1}\frac{(-1)^{l-1}N^{l-1}B_l}{l a^l}\right).
\]
括号中 \(B_l\) 为 Bernoulli 数。各项均为整，\(l\ge2\) 的项均被 \(p\) 整除。由于 \(S_j\bmod p\) 遍历所有单位，\(l=1\) 的项求和也被 \(p\) 整除，故
\[
 b_j\equiv\frac1{p-1}\sum_{a\in S_j}\frac{\log_p a-j}N\bmod p.
\]
在 \(X\) 基底中的系数为 \(A_j-B_j,B_j\)，二者至少一项达到 \(p^{h-1}\) 的绝对值。变量平移保持系数上确界，得证。

## 替换最低层

把最低层 Euler 导数从 \(-\gamma_p\) 改为 \(-r\) 时，所有 \(p\mid j\) 的 \(b_j\) 同时增加 \((\gamma_p-r)/N\)。若 \(r\) 是有理单位，则修改后的每个 \(B_j\) 都有赋值 \(1-2h\)，包括 \(h=1\)。因此这个损失遍及全部 \(N/p\) 个非空纤维。
