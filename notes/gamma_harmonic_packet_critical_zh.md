# 降低调和数截断精度后如何区分有理极限

沿用[稀疏下标代价](gamma_harmonic_packet_cost_zh.md)的 \(T=4^k\)。两个对数仍用长度参数 \(k\) 的有理式计算，只将其中的 \(g\) 改为[原调和数公式](gamma_harmonic_quarter_zh.md)在以下下标的值
\[
 c_0=6(1+\log(\pi/3)),\qquad M=\left\lceil \frac{4\log T}{3c_0}\right\rceil .
\]
记新代价为 \(C'_k\)。以下推导中
\[
 \gamma\in\mathbb Q\quad\Longrightarrow\quad C'_k\asymp T^{1/3}\sqrt k,
 \qquad
 \gamma\notin\mathbb Q\quad\Longrightarrow\quad
 C'_k\ll T^{1/3}k^{-1/4}\quad\text{无穷多次}.
\]
这里 \(C'_k\asymp1/\lambda_T(g)\) 仍然成立，因为前文推导该步没有用到 \(g\) 的精度。

## 误差量级

在余项积分中取 \(D=3M\)，令 \(U\) 服从形状 \(6M\)、速率 \(2\pi\) 的 Gamma 分布。取出 \(e^{-2\pi t}\) 后，积分绝对值为
\[
 \frac{2\Gamma(6M)}{(2\pi M)^{6M}}
 \mathbb E\left[\frac1{(1+(U/M)^2)(1-e^{-2\pi U})}\right].
\]
期望中的第二个因子换成 1 所致误差不超过 \(\sum_{l\ge2}l^{-6M}\)。第一因子有界且依概率收敛到 \(1/(1+9/\pi^2)\)。对数截断的指数更大，故由 Stirling 公式
\[
 |g-\gamma|\sim
 \frac{2\sqrt{\pi/3}}{1+9/\pi^2}\,M^{-1/2} e^{-c_0 M}
 \asymp E_k:=T^{-4/3}k^{-1/2}.
\]

## 有理情形

若 \(\gamma=a/b\) 既约，取分母 \(b\) 给出 \(\lambda_T(g)\le bT|g-\gamma|\)。任何更优分母 \(q\) 都有 \(q\ll T^2 E_k\)，故 \(q|g-\gamma|=o(1)\)，且 \(\|qg\|=O(E_k)\)。于是 \(b\mid q\)，而这时 \(\|qg\|=q|g-\gamma|\)。所以充分大时
\[
 \lambda_T(g)=bT|g-\gamma|.
\]

## 无理情形

设 \(R_k=E_k^{-1/2}=T^{2/3}k^{1/4}\)。连续两项的比值有界，故可取无穷多 \(k\)，使 \(\gamma\) 有收敛分母 \(q\asymp R_k\)。此时 \(\lambda_{R_k}(\gamma)\gg1\)。代入前文双向扰动估计得 \(\lambda_{R_k}(g)\gg1\)。由定义
\[
 \lambda_T(g)\ge (R_k/T)\lambda_{R_k}(g).
\]
这就给出所需子列。截断误差的平方根因子在这里留下了 \(k^{3/4}\) 的区分度。
