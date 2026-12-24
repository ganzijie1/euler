# 连续整数节点的两次插值

令 \(h_n=H_n-1/(2n)\)，
\[
 w_i=\frac{2(-1)^{N-i}i^{2N}}{(N-i)!(N+i)!},\qquad
 S_N=2\sum_{i=1}^Nw_i h_i-\sum_{i,j=1}^Nw_iw_j h_{ij}.
\]
这是在 \(1/i^2\) 插值到零的权重，故总质量为 1，对数项在组合中消去。对充分大的 N，
\[
 S_N<\gamma,\quad \log(\gamma-S_N)=-(\log(1+b^2)+o(1))N,\quad
 b=\pi+\arctan b,\ b>0.
\]

## 两次插值的误差

由[积分余项](gamma_quantum_filtersign_zh.md)并直接通分，得
\[
 J_N(a)=\sum_i w_i(\gamma+\log(ai)-h_{ai})
 =\int_0^\infty\frac{2}{t(e^{2\pi t}-1)}
 \prod_{j=1}^N\frac{t^2}{t^2+a^2 j^2}\,dt
\]
对正整数 a 成立。[连续节点实误差估计](gamma_cm_dickmanrecipbinetrate_zh.md)中同一个极小值计算给出 \(\log J_N(1)\sim-N\log(1+b^2)\)，此处密度与该文的比为 \(1+e^{-2\pi t}\)，在 1 与 2 之间。又
\[
 \gamma-S_N=2J_N(1)-\sum_i w_i J_N(i).
\]
由直接估计
\[
 J_N(i)\le\frac{2(2N-1)!\zeta(2N)}{(2\pi i)^{2N}(N!)^2}
\]
（此处 i 是正整数下标），乘上 \(|w_i|\) 后求和，用
\(\sum_{i=1}^N((N-i)!(N+i)!)^{-1}<4^N/(2N)!\)
可得总和至多 \(\exp(-2N\log N+O(N))\)。这证明符号和主项。

## 一族精确的局部分母

取 \(N=p^m+1,\ p^m\ge4\)，则
\[
 v_p(S_N)=2v_p(2)-2v_p((2N)!)-2m .
\]
写 \(B_i=(-1)^{N-i}\binom{2N}{N-i}i^{2N}\)。乘以 \(((2N)!/2)^2\) 后，第一部分是 \((2N)!\sum B_i h_i\)，第二部分为 \(-\sum B_i B_j h_{ij}\)。再乘以 \(p^{2m}\)。因 \(N^2<2p^{2m}\)，所有调和数在此缩放后 p 整，且对 \(H_{ij}\) 只有 \(ij\ge p^{2m}\) 时模 p 非零，此时同余于 1。校正项 \(1/(2ij)\) 在乘上 \(B_iB_j p^{2m}\) 后全被 p 整除，第一部分也被 p 整除。若 \(ij\ge p^{2m}\)，则 i、j 至少为 \(p^m\)，因为 \((p^m-1)(p^m+1)<p^{2m}\)。凡有一个下标是 \(p^m\)，对应 B 已被 p 整除，故仅剩 \(-B_N^2\ne0\bmod p\)。
