# 有理假设下五项判据的线性间隔

沿用
\[
 U_s=2[(s+1)h_{s+1}-sh_s]-s^2h_{s^2}
 +2s(s+1)h_{s(s+1)}-(s+1)^2h_{(s+1)^2},
 \quad h_n=H_n-\frac1{2n}.
\]
已知
\[
 U_s-\gamma=\frac1{6s(s+1)}+O(s^{-4}).
\]
令 \(A_s=\lfloor sU_s\rfloor+1\)。若 \(\gamma=a/b\) 为既约有理数，则
\[
 s(A_s-sU_s)\ge \frac{s}{b}+O(1).
\]

## 证明

写 \(s\gamma=m_s+\delta_s\)，其中
\[
 \delta_s\in\left\{0,\frac1b,\ldots,\frac{b-1}{b}\right\}.
\]
又
\[
 s(U_s-\gamma)=\frac1{6(s+1)}+O(s^{-3})>0.
\]
充分大时该量小于 \(1/(2b)\).

若 \(\delta_s=0\)，则
\[
 A_s-sU_s=1-s(U_s-\gamma),
\]
所以 \(s(A_s-sU_s)=s+O(1)\).

若 \(\delta_s>0\)，则
\[
 A_s-sU_s=1-\delta_s-s(U_s-\gamma)
 \ge \frac1b-O(s^{-1}),
\]
因此
\[
 s(A_s-sU_s)\ge\frac{s}{b}+O(1).
\]

所以五项判据中要求 \(s(A_s-sU_s)\) 落在固定有界区间无穷多次，确实排除了每一个有理 \(\gamma\)。它仍然需要从纯整数序列 \(U_s\) 本身证明该区间无穷多出现。
