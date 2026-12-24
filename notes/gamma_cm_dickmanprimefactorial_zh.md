# 由同一批代数根式产生的两种极限

令 X 沿素数趋于无穷，\(L=\log X,\ M=\lceil L^4\rceil\)，
\(h_M(n)=M(n^{1/M}-1)\)，定义代数数
\[
 A_X=h_M(X)-\sum_{p^j\le X}\frac{h_M(p)}{p^j},
 \qquad B_X=h_M(X)-\frac1X\sum_{n\le X}h_M(n).
\]
由[素数幂和](gamma_cm_dickmanprimechannel_zh.md)及 Stirling 公式，分别有 \(A_X\to\gamma,\ B_X\to1\)。

固定有限个偶整数 \(k_p\)，其余为零。取[根式自同构](gamma_cm_dickmanprimephase_zh.md)，规定所有 \(p^{1/m}\) 的相位为 \(\exp(2\pi i k_p/m)\)，并固定单位根。对每个整数 a 同时有
\[
 \lim_X\sigma^a A_X=\gamma-2\pi i a\sum_p\frac{k_p}{p-1},\qquad
 \lim_X\sigma^a B_X=1-2\pi i a\sum_p\frac{k_p}{p-1}.
\]
事实上
\[
 \sigma^a h_M(n)=\log n+2\pi i a\sum_p k_p v_p(n)+O_{a,k}(L^2/M)
\]
在 \(n\le X\) 一致成立。误差乘素数幂倒数和后仍为 \(o(1)\)。首项 \(h_M(X)\) 最终不变，因为 X 为增大的素数。在 A 中每个固定 p 的权系数趋于 \(1/(p-1)\)，在 B 中用 \(v_p(X!)/X\to1/(p-1)\) 即可。

## 减去后能得到什么

差 \(A_X-B_X\) 的极限为 \(\gamma-1\)，所有上述共轭作用均保持这一极限。因而固定素数相位变化对两种正则化的差没有作用。仅以这种变化率判定实极限是否有理，会把 B 的极限也误判为无理。
